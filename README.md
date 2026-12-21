# Seminole United website (proof of concept)

Static, multi-page site for Seminole United (Sanford, FL).

- `dist/` is the built site. Open `dist/index.html` or host the folder anywhere (GitHub Pages, Netlify, etc.).
- `src/site_data.py` holds the editable content (coaches, fees, schedules, board, blog posts, social posts).
- `src/style.css` is the stylesheet.
- `src/build.py` regenerates `dist/` from the source files.

Rebuild after editing: `cd src && python3 build.py`
