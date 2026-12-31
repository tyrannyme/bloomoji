# Bloomoji

An emoji selector for KDE Plasma on Wayland, written in [Blood](https://github.com/anomalyco/blood). Press `Meta+.`, click an emoji, and it's copied and out of your way.

It opens in about 2 milliseconds. Every emoji is drawn when it's built, so there is nothing to load, and it talks to the desktop directly, without a toolkit.

- Type to search. Your recent emoji come first, starting with the ones from KDE's emoji selector. Typos and missing letters are fine: `dstrd face` finds 🫪.
- Click or press Enter to copy and close. Escape closes.
- Right-click an emoji for its skin tones.
- Arrows, Page Up, Page Down, Home, End and Tab all move around.

## Install

You need Blood 0.0.28, `just`, Python with cairo and Pango, the Noto Sans and Noto Color Emoji fonts, and KDE Plasma.

```sh
just install
```

This puts it on `Meta+.` in place of KDE's emoji selector. `just uninstall` gives the shortcut back.

## Good to know

- It copies; it doesn't type the emoji for you.
- After copying, it stays in the background, without a window, until you copy something else. That's how the emoji stays on your clipboard.
- It has one look, dark.
- A small Python script draws the pictures once. The program itself is all Blood.
