"""
Tests for the codes, and for the site as it is built.
"""

import html.parser
import os
import posixpath
import struct
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import build
import codes
import documents


class Links(html.parser.HTMLParser):
    """
    Collect the links and the anchors in a page.
    """

    def __init__(self, text):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.links.extend(attrs[name] for name in ("href", "src") if name in attrs)
        if "id" in attrs:
            self.anchors.add(attrs["id"])


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


@pytest.fixture(scope="module", params=[False, True], ids=["server", "preview"])
def site(request, tmp_path_factory):
    result = build.Site(str(tmp_path_factory.mktemp("site")), preview=request.param)
    result.build()
    return result


def test_all_codes():
    found = codes.all_codes()
    assert len(found) == len(set(found)) == 256
    for code in found:
        codes.check(code)


@pytest.mark.parametrize("code", ["", "HJA", "HJAAA", "HJAX", "hjaa", "HJA\u2013"])
def test_bad_codes_are_refused(code):
    with pytest.raises(ValueError):
        codes.check(code)


def test_wording_matches_the_specification():
    specification = build.read_source("docs/SPECIFICATION.md")
    assert codes.readme_line("HJAA") in specification


@pytest.mark.parametrize("source, code", [
    ("docs/SPECIFICATION.md", "HJAA"), ("README.md", "HJAA"), ("README.md", "JAJA")])
def test_badges_match_the_documents(source, code):
    badge = codes.badge_markdown(code, "{}/{}".format(build.SITE, code))
    assert badge in build.read_source(source)


def test_every_code_has_its_own_page(site):
    for code in codes.all_codes():
        text = read(os.path.join(site.output, code, "index.html"))
        assert "<title>{}:".format(code) in text
        assert codes.readme_line(code) in text
        assert "message={}&amp;".format(code) in text
        assert "({}/{})".format(build.SITE, code) in text


def test_shared_pages_have_a_card(site):
    text = read(os.path.join(site.output, "HJAA", "index.html"))
    title = text.split("<title>")[1].split("</title>")[0]
    assert '<meta property="og:title" content="{}">'.format(title) in text
    assert '<meta property="og:url" content="{}/HJAA/">'.format(build.SITE) in text
    image = text.split('property="og:image" content="')[1].split('"')[0]
    assert image.startswith(build.SITE + "/")
    with open(os.path.join(site.output, image[len(build.SITE) + 1:]), "rb") as handle:
        header = handle.read(26)
    width, height, _, colour_type = struct.unpack(">IIBB", header[16:26])
    assert 'property="og:image:width" content="{}"'.format(width) in text
    assert 'property="og:image:height" content="{}"'.format(height) in text
    assert colour_type == 2, "The picture is not in full colour"


def test_every_internal_link_and_anchor_exists(site):
    pages = {}
    for directory, _, names in os.walk(site.output):
        for name in names:
            if name.endswith(".html"):
                path = os.path.join(directory, name)
                pages[os.path.relpath(path, site.output)] = Links(read(path))
    assert len(pages) == 256 + len(build.DOCUMENTS) + 2

    checked = 0
    for path, page in pages.items():
        for link in page.links:
            if link.startswith(("https:", "http:")):
                continue
            address, _, anchor = link.partition("#")
            if not address:
                target = path
            elif address.startswith("/"):
                assert not site.preview, (path, link)
                target = address[1:]
            else:
                target = posixpath.normpath(posixpath.join(posixpath.dirname(path), address))
            if target == "" or target.endswith("/"):
                target += "index.html"
            assert os.path.isfile(os.path.join(site.output, target)), (path, link)
            if anchor:
                assert anchor in pages[target].anchors, (path, link)
            checked += 1
    assert checked > 256


def test_broken_document_link_stops_the_build(tmp_path):
    site = build.Site(str(tmp_path))
    with pytest.raises(ValueError, match="MISSING.md"):
        documents.Document("# Title\n\n[text](MISSING.md)\n",
                           site.resolver("docs/SPECIFICATION.md", "specification"))


def test_other_files_are_not_replaced(tmp_path):
    (tmp_path / "precious.txt").write_text("keep")
    with pytest.raises(ValueError, match="did not write"):
        build.Site(str(tmp_path)).build()
    assert (tmp_path / "precious.txt").read_text() == "keep"


def test_rebuilding_removes_old_pages(tmp_path):
    site = build.Site(str(tmp_path))
    site.build()
    (tmp_path / "old.html").write_text("old")
    site.build()
    assert not (tmp_path / "old.html").exists()
