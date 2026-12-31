#!/bin/sh
# Moves Meta+. from KDE's emoji selector to Bloomoji: `take_shortcut.sh`.
# `take_shortcut.sh back` gives it back.
set -e
theirs="org.kde.plasma.emojier.desktop _launch Emoji Emoji"
ours="bloomoji.desktop _launch Bloomoji Bloomoji"
# Meta+. and Meta+Ctrl+Alt+Shift+Space, the emoji key of some keyboards, as Qt numbers them
keys="2 4 268435502 0 0 0 4 503316512 0 0 0"
give() { busctl --user call org.kde.kglobalaccel /kglobalaccel org.kde.KGlobalAccel setForeignShortcutKeys "asa(ai)" 4 "$@"; }
known() { busctl --user call org.kde.kglobalaccel /kglobalaccel org.kde.KGlobalAccel allActionsForComponent as 1 bloomoji.desktop | grep -q _launch; }
# The desktop takes a moment to notice a program that was just installed.
i=0; until known || [ $i = 50 ]; do sleep 0.2; i=$((i + 1)); done
if [ "$1" = back ]; then give $ours 0; give $theirs $keys; else give $theirs 0; give $ours $keys; fi
