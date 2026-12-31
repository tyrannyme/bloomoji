# Opens the emoji selector
play: build
    build/bloomoji

# Builds build/bloomoji, one file with everything in it
build: pictures
    blood build -o build/program --release --opt 3
    build/maker attach build/program build/pictures.bin build/bloomoji
    chmod +x build/bloomoji

# Draws the emoji, letters and icons again if the code that does it changed
pictures:
    @mkdir -p build
    blood build bloomoji.maker.main -o build/maker --release --opt 3
    @cmp -s build/maker build/maker.drawn || (build/maker draw build/pictures.bin && cp build/maker build/maker.drawn)

# Installs Bloomoji for you and puts it on Meta+.
install: build
    build/bloomoji install

# Gives Meta+. back to KDE's emoji selector and removes Bloomoji
uninstall: build
    build/bloomoji uninstall

# Checks and tests the code
check:
    blood check
    blood test
