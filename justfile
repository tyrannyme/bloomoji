# Opens the emoji selector
play: build
    build/bloomoji

# Builds build/bloomoji, one file with everything in it
build: pictures
    blood build -o build/program --release --opt 3
    python3 tools/attach_pictures.py build/program build/pictures.bin build/bloomoji

# Draws the emoji, letters and icons again if the script that does it changed
pictures:
    @mkdir -p build
    @[ build/pictures.bin -nt tools/draw_pictures.py ] || python3 tools/draw_pictures.py

# Checks and tests the code
check:
    blood check
    blood test

# Installs Bloomoji for you and puts it on Meta+.
install: build
    install -Dm755 build/bloomoji ~/.local/bin/bloomoji
    install -Dm644 bloomoji.desktop ~/.local/share/applications/bloomoji.desktop
    sed -i "s|^Exec=.*|Exec=$HOME/.local/bin/bloomoji|" ~/.local/share/applications/bloomoji.desktop
    kbuildsycoca6 >/dev/null 2>&1
    tools/take_shortcut.sh

# Gives Meta+. back to KDE's emoji selector and removes Bloomoji
uninstall:
    tools/take_shortcut.sh back
    rm -f ~/.local/bin/bloomoji ~/.local/share/applications/bloomoji.desktop
    kbuildsycoca6 >/dev/null 2>&1
