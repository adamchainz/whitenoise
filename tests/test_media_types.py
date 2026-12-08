from __future__ import annotations

import pytest

from whitenoise.media_types import MediaTypes


def test_matched_filename():
    result = MediaTypes().get_type("static/apple-app-site-association")
    assert result == "application/json"


def test_matched_filename_cased():
    result = MediaTypes().get_type("static/Apple-App-Site-Association")
    assert result == "application/json"


def test_matched_extension():
    result = MediaTypes().get_type("static/app.js")
    assert result == "text/javascript"


def test_unmatched_extension():
    result = MediaTypes().get_type("static/app.example-unmatched")
    assert result == "application/octet-stream"


def test_extra_types():
    types = MediaTypes(extra_types={".js": "application/javascript"})
    result = types.get_type("static/app.js")
    assert result == "application/javascript"


@pytest.mark.parametrize(
    "path,expected",
    [
        ("static/app.js.map", "application/json"),
        ("static/font.otf", "font/otf"),
        ("static/font.ttf", "font/ttf"),
        ("static/captions.vtt", "text/vtt"),
        ("static/site.webmanifest", "application/manifest+json"),
    ],
)
def test_extra_default_types(path, expected):
    assert MediaTypes().get_type(path) == expected
