# Apps

The landing page, privacy policies and support pages for these iPhone apps: Bellwork, Calçada, Cherish, Tolle Lege, Day Trips, Routine Deck and Ninefold.

Plain HTML and one stylesheet. No scripts, cookies, analytics or outside fonts.

Each privacy policy says only what the app's own code shows. If an app starts sending data anywhere (a server, analytics, crash reports, sign-in), change its policy before that version ships.

## Addresses (once GitHub Pages is on)

| App | Privacy policy URL | Support URL |
|---|---|---|
| Bellwork | https://asaphy.github.io/apps/bellwork/privacy/ | https://asaphy.github.io/apps/bellwork/support/ |
| Calçada | https://asaphy.github.io/apps/calcada/privacy/ | https://asaphy.github.io/apps/calcada/support/ |
| Cherish | https://asaphy.github.io/apps/cherish/privacy/ | https://asaphy.github.io/apps/cherish/support/ |
| Tolle Lege | https://asaphy.github.io/apps/tolle-lege/privacy/ | https://asaphy.github.io/apps/tolle-lege/support/ |
| Day Trips | https://asaphy.github.io/apps/day-trips/privacy/ | https://asaphy.github.io/apps/day-trips/support/ |
| Routine Deck | https://asaphy.github.io/apps/routine-deck/privacy/ | https://asaphy.github.io/apps/routine-deck/support/ |
| Ninefold | https://asaphy.github.io/apps/ninefold/privacy/ | https://asaphy.github.io/apps/ninefold/support/ |
| Bookhound | https://asaphy.github.io/apps/bookhound/privacy/ | https://asaphy.github.io/apps/bookhound/support/ |

## Before publishing

1. The support email is `asaph.yuan@gmail.com`. To change it, edit `EMAIL` in `tools/content.py` and build again (below).
2. Make the repository public, then Settings > Pages > Deploy from a branch > `main` / root.

## Changing a page

Edit `tools/content.py` (the words) or `tools/style.css`, then from the repository folder:

```
python3 tools/build.py . && cp tools/style.css style.css
```
