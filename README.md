# Dashboard

A small, live system dashboard for the Xfce desktop. It shows CPU usage, RAM
usage and CPU temperature at a glance, in a lean window that stays out of
the way.

The window uses Light, Dark, Autumn and Winter palettes, with Dark as the
default. Values refresh about every two seconds.

![Dashboard showing CPU, RAM and temperature](screenshots/dashboard-en.png)

## Requirements

- python3
- python3-gi
- gir1.2-gtk-3.0

These are the usual Debian and Ubuntu package names. The app itself
installs without sudo.

## Run from this folder

```sh
./run
```

## Install (no sudo)

```sh
./install.sh
```

This copies the app to `~/.local` (the program, a Whisker menu entry and
the icon). Make sure `~/.local/bin` is on your `PATH`.

To uninstall:

```sh
./install.sh uninstall
```

You can also install somewhere else: `PREFIX=/tmp/demo ./install.sh`.

## Optional Super+D shortcut (Xfce)

Only bind this if the key is still free. It does not change other
shortcuts. The command below sets Super+D only when it is unset:

```sh
xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d' >/dev/null 2>&1 || xfconf-query -c xfce4-keyboard-shortcuts -n -t string -p '/commands/custom/<Super>d' -s "$HOME/.local/bin/dashboard"
```

To check the current binding first:

```sh
xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d'
```

Undo the shortcut only if it still points at Dashboard:

```sh
cur=$(xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d' 2>/dev/null || true)
[ "$cur" = "$HOME/.local/bin/dashboard" ] && xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d' -r
```

## Settings

`~/.config/org.dalibor.Dashboard/settings.json` stores the theme. There
is only this one setting on purpose — good defaults, few options. You
can change the theme from the list in the header bar.

## Translations

Source strings are English. Slovak lives in `po/sk.po`. `./run` and
`./install.sh` compile the translations automatically (`msgfmt` if you
have it, otherwise a tiny built-in writer).

## Credits

Dashboard is by **Gymbor & Tux Boss**.

## License

MIT. See [LICENSE](LICENSE).
