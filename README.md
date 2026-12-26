# Bushi website demo

Live: https://nick-oxa.github.io/bushi-demo/

`index.html` is the whole website in one file: text, design, code and pictures. Copy it to any web server and it works. Only the fonts load from Google Fonts.

To change something, edit the readable version in `source/`:

| | |
|---|---|
| `source/index.html` | The page: text in Macedonian and English, design and code |
| `source/assets/` | The pictures |
| `source/build.py` | Packs the page and pictures into `index.html` |
| `source/3d/` | Blender scripts that made the 3D pictures (only needed to change them) |

After an edit, with Python installed:

```
cd source
python build.py
```

## Before going live

- The contact form is in demo mode and sends nothing. Set `FORM_ENDPOINT` in `source/index.html` to turn it on.
- Remove the `noindex` line in `source/index.html` so search engines can find the site.
- Prices and claims in the text are placeholders until confirmed.
