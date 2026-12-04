import re
from urllib.parse import unquote

import pytest

from app import app
from courses import COURSES, EMAIL, FEATURE_GROUPS, build_mailto


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_home_page_shows_profile(client):
    html = client.get("/").get_data(as_text=True)
    for course in COURSES:
        assert course["name"].replace("&", "&amp;") in html
    assert EMAIL in html
    assert "10 years" in html
    assert "Python" in html and "JavaScript" in html
    assert "not affiliated with Anthropic" in html
    assert html.count("Live · 1-to-1 or Group") == 3
    assert "tel:" not in html
    assert not re.search(r"[$€£]\s?\d", html), "prices must not be published"


def test_home_page_lists_all_17_features(client):
    html = client.get("/").get_data(as_text=True)
    assert sum(len(g["items"]) for g in FEATURE_GROUPS) == 17
    assert html.count('class="feature"') == 17


@pytest.mark.parametrize("slug,lessons", [
    ("course-basics", 6), ("course-projects", 8), ("course-advanced", 8)])
def test_course_detail_page(client, slug, lessons):
    resp = client.get(f"/course/{slug}/")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert html.count('class="lesson"') == lessons
    assert "Final project" in html
    assert "Practice in class" in html
    assert f"mailto:{EMAIL}" in html


def test_unknown_course_is_404(client):
    assert client.get("/course/nope/").status_code == 404


def test_mailto_encodes_ampersand_in_course_name():
    link = build_mailto("Advanced & Automation")
    assert link.startswith(f"mailto:{EMAIL}?subject=")
    subject_raw = link.split("subject=")[1].split("&body=")[0]
    assert "%26" in subject_raw and "&" not in subject_raw
    assert unquote(subject_raw) == "Price enquiry: Advanced & Automation"
    body = unquote(link.split("&body=")[1])
    assert "1-to-1 or Group" in body
    assert "Your country / time zone" in body
