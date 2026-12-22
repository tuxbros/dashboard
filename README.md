<div align="center">

<img src="data/dashboard.svg" alt="BroDash icon" width="96" height="96">

<h1>BroDash</h1>

<p><strong>A small, live system dashboard for the Xfce desktop.</strong><br>
CPU, RAM and temperature at a glance — in a lean window that stays out of the way.</p>

<p>
<img src="https://img.shields.io/badge/Debian%20%2F%20Xfce-0f766e?style=flat-square&logo=debian&logoColor=white" alt="Debian / Xfce">
<img src="https://img.shields.io/badge/Python%203%20%C2%B7%20GTK%203-6d28d9?style=flat-square&logo=python&logoColor=white" alt="Python 3 · GTK 3">
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square" alt="License: MIT"></a>
<img src="https://img.shields.io/badge/by-Tux%20Bros-334155?style=flat-square" alt="Tux Bros">
</p>

<table>
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/dark.png" alt="BroDash in the Dark theme" width="360"><br>
      <b>Dark</b> · teal &amp; purple (default)
    </td>
    <td align="center" width="50%">
      <img src="screenshots/winter.png" alt="BroDash in the Icy Winter theme" width="360"><br>
      <b>Icy Winter</b> · cool and bright
    </td>
   <td align="center" width="50%">
      <img src="screenshots/light.png" alt="BroDash in the Light theme" width="360"><br>
      <b>Dark</b> · teal &amp; purple (default)
    </td>
     <td align="center" width="50%">
      <img src="screenshots/autumn.png" alt="BroDash in the Autumn theme" width="360"><br>
      <b>Dark</b> · teal &amp; purple (default)
    </td>
  </tr>
</table>

</div>

## Highlights

- **Live at a glance** — CPU, RAM and CPU temperature, refreshed about every two seconds.
- **Four built-in themes** — led by Dark and Icy Winter, plus Light and Autumn. Pick one from the header bar.
- **Good defaults, few options** — one setting on purpose: the theme.
- **No sudo needed** — install under `~/.local` with a single script, or use the `.deb`.
- **Tiny footprint** — plain Python 3 and GTK 3, nothing else. English and Slovak included.

## Quick start

Run it straight from this folder:

```sh
./run
```

Install for your user (no sudo):

```sh
./install.sh
```

Or install the Debian package:

```sh
sudo apt install ./brodash_1.1.0_all.deb
```

This adds `brodash` (with a `dashboard` compatibility command), a Whisker menu entry and the icon.

<details>
<summary><b>Requirements</b></summary>

<br>

- `python3`
- `python3-gi`
- `gir1.2-gtk-3.0`

These are the usual Debian and Ubuntu package names.

</details>

<details>
<summary><b>Uninstall &amp; custom location</b></summary>

<br>

Remove a `~/.local` install:

```sh
./install.sh uninstall
```

Install somewhere else:

```sh
PREFIX=/tmp/demo ./install.sh
```

</details>

<details>
<summary><b>Optional Super+D shortcut (Xfce)</b></summary>

<br>

Sets Super+D only if the key is still free:

```sh
xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d' >/dev/null 2>&1 || xfconf-query -c xfce4-keyboard-shortcuts -n -t string -p '/commands/custom/<Super>d' -s "brodash"
```

Undo it, only if it still points at BroDash:

```sh
cur=$(xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d' 2>/dev/null || true)
[ "$cur" = "brodash" ] && xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d' -r
```

</details>

<details>
<summary><b>Settings &amp; translations</b></summary>

<br>

The theme is stored in `~/.config/io.github.tuxbros.BroDash/settings.json`.

Source strings are English; Slovak lives in `po/sk.po`. `./run` and `./install.sh` compile translations automatically.

</details>

---

<div align="center">
<sub>MIT License · Built by <b>Tux Bros</b></sub>
</div>
