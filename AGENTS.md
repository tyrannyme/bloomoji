This is a Blood 0.0.28 package. Use `blood guide <topic>` and `blood map --sig` for the language and library. Keep the program and build tools in Blood.

- Run `just check` after code changes. It runs `blood check` and `blood test`.
- `just build` targets generic x86-64 without RELR. The attach tool adds the notices, fonts and emoji dictionary from `assets/` to `build/bloomoji`. A plain `blood run` lacks those assets.
- `maker/draw.blood` renders pictures for each scale. `cache.blood` maps them from the user cache. Layout and input use desktop coordinates. Convert to pixels at paint time using the scale in 120ths.
- Test only in a hidden nested `kwin_wayland --virtual` with its own session bus, HOME, XDG_RUNTIME_DIR, XDG_CACHE_HOME, XDG_CONFIG_HOME, XDG_DATA_HOME and XDG_STATE_HOME. Keep shortcuts, clipboard, screenshots and installs off the real desktop.
- `bloomoji --times` prints monotonic timestamps for the first frame and copy. Measure cached starts separately from drawing a new scale.
