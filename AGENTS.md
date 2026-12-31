This is a Blood package (`package.blood` + `.blood` files).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
Run `blood check` and `blood test` after edits (both auto-sync disk).

- `just build` makes `build/bloomoji`: the program with the pictures attached to its end. `blood run` alone has no pictures.
- `just check` checks and tests. Try windows, clicks and the clipboard in a nested `kwin_wayland --virtual` with its own `HOME` and `XDG_RUNTIME_DIR`, never on the real desktop.
- `bloomoji --times` prints when the first picture was sent and when the emoji was copied.
- `maker/` draws the pictures from the fonts at build time: `shape.blood` finds an emoji's glyph, `colour.blood` draws it, `icons.blood` has the window and icons.
