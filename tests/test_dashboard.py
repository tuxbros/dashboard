#!/usr/bin/python3
"""Metric tests for Dashboard (no display needed)."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Import the app module without launching GTK: load the metric functions
# by executing only the pre-GTK part is awkward, so we import after setting
# argv to --help would exit. Instead, load the file as a library by path
# after we know --print-stats / help are not used. Importing the module
# will try GTK at the bottom... unless we load just the functions.

# The source is a script. Import via runpy after blocking the GTK path
# by pretending we only want the module. We import by compiling the file
# up to a marker, or simply add the src dir and import after argv tweak.

# Easier: exec the file's metric section by importing with a preload hook.
# We'll import by running the file as a module with DASHBOARD_IMPORT=1.
# To keep the app simple, tests import functions by loading the source
# as text up through print_stats helpers, without GTK.

SRC = ROOT / "src" / "dashboard"
text = SRC.read_text(encoding="utf-8")
# Cut off at the GTK import so tests need no display.
cut = text.split("import gi  # noqa: E402", 1)[0]
ns = {"__name__": "dashboard_metrics"}
_argv = sys.argv
sys.argv = ["dashboard"]
try:
    exec(compile(cut, str(SRC), "exec"), ns)
finally:
    sys.argv = _argv


class CpuRamTests(unittest.TestCase):
    def test_cpu_percent_known_delta(self):
        # total +100, idle +40  => usage 60 %
        prev = (1000, 800)
        curr = (1100, 840)
        self.assertAlmostEqual(ns["cpu_percent_from"](prev, curr), 60.0)

    def test_cpu_percent_none_on_bad_input(self):
        self.assertIsNone(ns["cpu_percent_from"](None, (1, 0)))
        self.assertIsNone(ns["cpu_percent_from"]((1, 0), (1, 0)))

    def test_read_cpu_times_from_proc(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "stat"
            path.write_text("cpu  10 0 10 80 10 0 0 0 0 0\ncpu0 10 0 10 80 10\n")
            times = ns["read_cpu_times"](str(path))
            self.assertEqual(times, (110, 90))

    def test_read_ram_from_meminfo(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "meminfo"
            path.write_text(
                "MemTotal:       8000000 kB\n"
                "MemFree:        1000000 kB\n"
                "MemAvailable:   2000000 kB\n"
            )
            percent, used, total = ns["read_ram"](str(path))
            self.assertEqual(total, 8000000 * 1024)
            self.assertEqual(used, 6000000 * 1024)
            self.assertAlmostEqual(percent, 75.0)

    def test_formatters(self):
        self.assertEqual(ns["format_percent"](23.4), "23 %")
        self.assertEqual(ns["format_percent"](None), "—")
        self.assertEqual(ns["format_temp"](47.2), "47 °C")
        self.assertEqual(ns["format_temp"](None), "—")
        self.assertEqual(ns["format_bytes"](6.1 * 1024 ** 3), "6.1 GB")
        self.assertEqual(ns["format_bytes"](16 * 1024 ** 3), "16 GB")


class TempTests(unittest.TestCase):
    def _tree(self, hwmon=None, thermal=None):
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name) / "class"
        if hwmon:
            for name, files in hwmon.items():
                folder = root / "hwmon" / name
                folder.mkdir(parents=True)
                for fname, value in files.items():
                    (folder / fname).write_text(value)
        if thermal:
            for name, files in thermal.items():
                folder = root / "thermal" / name
                folder.mkdir(parents=True)
                for fname, value in files.items():
                    (folder / fname).write_text(value)
        self.addCleanup(tmp.cleanup)
        return str(root)

    def test_prefers_k10temp_tctl(self):
        sys_class = self._tree(
            hwmon={
                "hwmon0": {
                    "name": "nvme\n",
                    "temp1_input": "42000\n",
                    "temp1_label": "Composite\n",
                },
                "hwmon1": {
                    "name": "k10temp\n",
                    "temp1_input": "51234\n",
                    "temp1_label": "Tctl\n",
                    "temp2_input": "49000\n",
                    "temp2_label": "Tdie\n",
                },
            },
            thermal={
                "thermal_zone0": {"type": "acpitz\n", "temp": "40000\n"},
            },
        )
        celsius, source = ns["read_cpu_temp"](sys_class)
        self.assertAlmostEqual(celsius, 51.234)
        self.assertIn("k10temp", source)
        self.assertIn("Tctl", source)

    def test_coretemp_package_over_core(self):
        sys_class = self._tree(
            hwmon={
                "hwmon0": {
                    "name": "coretemp\n",
                    "temp1_input": "55000\n",
                    "temp1_label": "Package id 0\n",
                    "temp2_input": "70000\n",
                    "temp2_label": "Core 0\n",
                },
            }
        )
        celsius, source = ns["read_cpu_temp"](sys_class)
        self.assertAlmostEqual(celsius, 55.0)
        self.assertIn("Package", source)

    def test_missing_sensor_is_none(self):
        sys_class = self._tree(
            hwmon={
                "hwmon0": {
                    "name": "nvme\n",
                    "temp1_input": "42000\n",
                    "temp1_label": "Composite\n",
                },
            }
        )
        self.assertIsNone(ns["read_cpu_temp"](sys_class))

    def test_bogus_values_ignored(self):
        sys_class = self._tree(
            thermal={
                "thermal_zone0": {"type": "x86_pkg_temp\n", "temp": "0\n"},
            }
        )
        self.assertIsNone(ns["read_cpu_temp"](sys_class))

    def test_degrees_not_milli(self):
        sys_class = self._tree(
            thermal={
                "thermal_zone0": {"type": "x86_pkg_temp\n", "temp": "47\n"},
            }
        )
        celsius, source = ns["read_cpu_temp"](sys_class)
        self.assertAlmostEqual(celsius, 47.0)
        self.assertEqual(source, "x86_pkg_temp")

    def test_milli_to_celsius(self):
        self.assertAlmostEqual(ns["milli_to_celsius"](51234), 51.234)
        self.assertAlmostEqual(ns["milli_to_celsius"](47), 47.0)
        self.assertIsNone(ns["milli_to_celsius"](0))
        self.assertIsNone(ns["milli_to_celsius"](200000))


class LiveHostTests(unittest.TestCase):
    def test_real_proc_files(self):
        times = ns["read_cpu_times"]()
        self.assertIsNotNone(times)
        ram = ns["read_ram"]()
        self.assertIsNotNone(ram)
        percent, used, total = ram
        self.assertGreater(total, 0)
        self.assertGreaterEqual(used, 0)
        self.assertLessEqual(used, total)
        self.assertGreaterEqual(percent, 0)
        self.assertLessEqual(percent, 100)


if __name__ == "__main__":
    unittest.main()
