"""Export the Flask site to static HTML in build/ (works on GitHub Pages or any static host)."""
from flask_frozen import Freezer

from app import app
from courses import COURSES

app.config.update(FREEZER_DESTINATION="build", FREEZER_RELATIVE_URLS=True, FREEZER_REMOVE_EXTRA_FILES=True)
freezer = Freezer(app)


@freezer.register_generator
def course():
    for c in COURSES:
        yield {"slug": c["slug"]}


if __name__ == "__main__":
    freezer.freeze()
    print("Static site written to build/")
