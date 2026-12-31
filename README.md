<p align="center"><img alt="Bloomoji" src=".github/bloomoji.png" width="1280"></p>

# Bloomoji

An emoji selector for KDE Plasma. Press `Meta+.`, click an emoji, and it's copied and out of your way.

<p align="center">
  <a href="https://github.com/tyrannyme/bloomoji/actions/workflows/ci.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/github/tyrannyme/bloomoji/ci.svg?variant=outline&amp;size=sm&amp;font=geist&amp;mode=dark"><img alt="CI status" src="https://shieldcn.dev/github/tyrannyme/bloomoji/ci.svg?variant=outline&amp;size=sm&amp;font=geist&amp;mode=light"></picture></a>
  <a href="https://blood-lang.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/badge/written%20in-Blood-F81D3B.svg?variant=secondary&amp;size=sm&amp;font=geist&amp;mode=dark"><img alt="Written in Blood" src="https://shieldcn.dev/badge/written%20in-Blood-F81D3B.svg?variant=secondary&amp;size=sm&amp;font=geist&amp;mode=light"></picture></a>
  <a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/badge/license-MIT-71717A.svg?variant=secondary&amp;size=sm&amp;font=geist&amp;mode=dark"><img alt="MIT license" src="https://shieldcn.dev/badge/license-MIT-71717A.svg?variant=secondary&amp;size=sm&amp;font=geist&amp;mode=light"></picture></a>
</p>

It opens in about 2 milliseconds on the computer it was made on. The first time, and after a change of screen scale, it takes a moment longer to draw its pictures.

- **Type to search.** Typos and missing letters are fine: `dstrd face` finds 🫪.
- **Click or press Enter** to copy and close. Escape closes.
- **Right-click** an emoji for its skin tones.
- **Your recent emoji come first.** On the first start, they are the ones from KDE's own emoji selector.

## Install

You need KDE Plasma 6 on Wayland and a 64-bit PC (x86-64) with glibc 2.34 or newer.

```sh
curl -LO https://github.com/tyrannyme/bloomoji/releases/latest/download/bloomoji
chmod +x bloomoji
./bloomoji install
```

This copies it to `~/.local/bin` and gives it `Meta+.`, which KDE's emoji selector has now. It needs no `sudo`, and you can delete the downloaded file afterwards. To update, do the same again.

`~/.local/bin/bloomoji uninstall` removes it and gives the shortcut back to KDE.

## Good to know

- It copies the emoji. It doesn't type it for you.
- After copying, it stays in the background, without a window, until you copy something else. That's how the emoji stays on your clipboard.
- It keeps its pictures in `~/.cache/bloomoji`: 17 MB at 100 % scale, 66 MB at 200 %.
- Emoji names are in English. Bloomoji picks up KDE’s colour scheme and accent each time it opens.
- It never uses the network.

## Build it yourself

It is written in [Blood](https://blood-lang.org), a language in early pre-alpha. You need Blood 0.0.28, Clang 16 or newer, and [just](https://just.systems).

```sh
git clone https://github.com/tyrannyme/bloomoji.git
cd bloomoji
just install
```

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) for what fits and the checks to run. Report suspected vulnerabilities as [SECURITY.md](SECURITY.md) describes, not in a public issue.

## Licence

[MIT](LICENSE). The emoji and letters are from the [Noto](https://fonts.google.com/noto) fonts, and the emoji names are from [Unicode CLDR](https://cldr.unicode.org). Their licences are in [`assets`](assets/NOTICE).
