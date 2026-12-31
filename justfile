# Opens the emoji selector
play: build
    build/bloomoji

# Builds build/bloomoji, one file with everything in it
build:
    @mkdir -p build
    BLOOD_CPU=generic BLOOD_NO_RELR=1 blood build -o build/program --release --opt 3
    blood build bloomoji.attach.main -o build/attach --release --opt 3
    build/attach build/program assets/Noto-COLRv1.ttf assets/NotoSans-Regular.ttf assets/emoji.dict build/bloomoji LICENSE assets/NOTICE assets/OFL.txt assets/Unicode.txt assets/Blood.txt
    chmod +x build/bloomoji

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
