# tools

Scripts that draw the SVG images in `assets/`. They use only the Python standard library.

| Script | Output | When |
|---|---|---|
| `make_header.py` | `assets/header.svg` | by hand |
| `make_toolkit.py` | `assets/toolkit.svg` | by hand |
| `make_divider.py` | `assets/divider.svg` | by hand |
| `make_text_panels.py` | `assets/about.svg`, `assets/languages.svg`, `assets/heading_*.svg`, `assets/projects/p0*.svg` | by hand |
| `make_contrib3d.py` | `assets/contrib3d.svg` | daily, by `.github/workflows/contrib3d.yml` |

```bash
python tools/make_header.py assets/header.svg
python tools/make_toolkit.py assets/toolkit.svg
python tools/make_divider.py assets/divider.svg
python tools/make_text_panels.py assets
python tools/make_contrib3d.py assets/contrib3d.svg            # sample data
python tools/make_contrib3d.py assets/contrib3d.svg cal.json   # real data from the GraphQL API
```

The header and toolkit embed their fonts and icons, which are not stored in this repository.
To redraw them, put these files next to the scripts first:

- `tools/fonts/orbitron800.woff2`, `tools/fonts/jbmono400.woff2` and `tools/fonts/jbmono600.woff2`:
  Orbitron 800 and JetBrains Mono 400 and 600 from Google Fonts (SIL Open Font License).

GitHub removes colour and CSS from README text, which is why the About panel, the headings and
the project cards are images too. Their text lives in `make_text_panels.py`; edit it there and
rerun the script.
- `tools/icons/<name>.svg`: icons from [skillicons.dev](https://skillicons.dev) (MIT licence),
  for example `https://skillicons.dev/icons?i=python`. The names are listed in `make_toolkit.py`.
