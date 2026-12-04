"""TechLab profile site, built with Flask.

Run locally:   python app.py          -> http://127.0.0.1:5000
Static export: python freeze.py       -> build/ (for GitHub Pages)
"""
from flask import Flask, abort, render_template

from courses import COURSES, COURSES_BY_SLUG, EMAIL, FEATURE_GROUPS, build_mailto

app = Flask(__name__)
app.jinja_env.globals.update(EMAIL=EMAIL, COURSES=COURSES, build_mailto=build_mailto)


@app.route("/")
def home():
    return render_template("index.html", groups=FEATURE_GROUPS)


@app.route("/course/<slug>/")
def course(slug):
    c = COURSES_BY_SLUG.get(slug)
    if c is None:
        abort(404)
    others = [o for o in COURSES if o is not c]
    return render_template("course.html", c=c, others=others)


if __name__ == "__main__":
    app.run(debug=True)
