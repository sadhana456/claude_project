# TechLab — Claude Code Classes

Profile website for TechLab: live Claude Code courses for international students. Built with Python and Flask.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python app.py                 # open http://127.0.0.1:5000
```

## Edit the content

All text for the courses, lessons and feature list lives in `courses.py`. Change it there; the pages update automatically.

| File | What it does |
|------|--------------|
| `courses.py` | Contact email, the 17 features, the 3 courses and every lesson |
| `app.py` | Flask routes: `/` and `/course/<slug>/` |
| `templates/` | Page layouts (Jinja) |
| `static/` | Styles and the small copy-email script |
| `freeze.py` | Exports the site as static HTML to `build/` |

## Test and export

```bash
pytest            # checks pages, lesson counts, email links, no prices
python freeze.py  # writes static site to build/ (for GitHub Pages)
```

## Live site

Every push to main runs the tests, builds the site and publishes it to GitHub Pages:
https://sadhana456.github.io/techlab-claude-code/

