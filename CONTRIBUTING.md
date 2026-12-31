# Contributing to Bloomoji

Bloomoji does one thing: it copies an emoji, fast. It should stay small.

## What fits

- Fixes, above all for screens, keyboards and Plasma versions we don't have.
- New emoji, when the Noto font and Unicode's names have them.
- Anything that makes it start sooner.

Typing the emoji for you, other desktops' shortcuts, settings and themes are out of scope. For anything large, open an issue first.

## Setup

You need Linux on x86-64, Clang 16 or newer, [just](https://just.systems) and Blood 0.0.28. `.github/install-blood.sh` installs that version of Blood with its own installer. `blood guide` explains the language, and [AGENTS.md](AGENTS.md) says where things are and how to try the window without touching your own desktop.

## The checks

CI runs these:

```sh
just check
just build
```

CI has no desktop, so it can't open the window. Try your change in Plasma, at 100 % and at one other screen scale, and say in the pull request what you tried.

## Pull requests

Say what changed and why, and add a test when behaviour changes. If you change how it starts, give the times from `bloomoji --times` before and after.

## New emoji

Replace `Noto-COLRv1.ttf` and `emoji.dict` in `assets/` with newer ones. `emoji.dict` is `/usr/share/plasma/emoji/en.dict` from Plasma. The build stays the same.

## Releases

Set the version in `package.blood`, commit, and push a matching tag such as `v0.2.0`. GitHub Actions builds it and publishes the release.

## Security

Do not open a public issue for a vulnerability. See [SECURITY.md](SECURITY.md).

## Licence

By contributing, you agree that your contributions are licensed under the [MIT licence](LICENSE).
