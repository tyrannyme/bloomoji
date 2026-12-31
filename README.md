# Bloomoji

Press `Meta+.`, type to search, then click an emoji or press Enter. Bloomoji copies it and closes. Right-click for skin tones. Your recent emoji come first.

Bloomoji runs on x86-64 Linux with glibc 2.34 or newer and KDE Plasma 6 on Wayland. It includes both fonts and draws the pictures once for each screen scale.

## Install

Run `./bloomoji install` in your Plasma session. This checks the desktop, prepares the pictures and assigns `Meta+.` to Bloomoji. It uses `busctl` and `kbuildsycoca6`.

After copying, Bloomoji stays in the background until you copy something else.

Run `bloomoji uninstall` to restore KDE’s shortcut and remove the program and cached pictures. Your recent emoji are kept.

## Build

With Blood 0.0.28, Clang and just installed, run `just build`. The complete program is `build/bloomoji`. Run `just install` to build and install it.
