#!/usr/bin/env python3
"""
Build the DITD codes web site as static files.

The documents come from the repository's Markdown, and the page for each code
comes from codes.py.
"""

import argparse
import os
import posixpath
import re
import shutil
import sys

import jinja2

import codes
import documents

HERE = os.path.dirname(os.path.abspath(__file__))
REPOSITORY = os.path.dirname(HERE)

SITE = "https://ditd-codes.org"
GITHUB = "https://github.com/gerph/ditd-codes"

# The repository's documents, and the page of the site that each becomes.
DOCUMENTS = {
    "docs/SPECIFICATION.md": "specification",
    "docs/BACKGROUND.md": "background",
    "docs/DELIBERATIONS.md": "deliberations",
    "trials/README.md": "trials",
    "trials/2027-01-projects.md": "trials/2027-01-projects",
    "trials/ditd-codes.md": "trials/ditd-codes",
}

# How the web site itself was made, shown at the foot of each page.
SITE_CODE = "JAA-"

# The code shown on the front page, and the ones listed below it.
FRONT_CODE = "HJAA"
EXAMPLES = ("HHHH", "HHJA", "HJAA", "JAAA", "AA-A")

# Written in the output directory, to show that it is ours to replace.
MARKER = ".ditd-site"


class Site:
    """
    The site being built: where it is written, and how its pages link.
    """

    def __init__(self, output, preview=False):
        """
        Write to the directory *output*.

        With *preview*, links name files, so that the pages can be opened from
        the disc without a web server.
        """
        self.output = output
        self.preview = preview
        self.templates = jinja2.Environment(
            loader=jinja2.FileSystemLoader(os.path.join(HERE, "templates")),
            autoescape=True, undefined=jinja2.StrictUndefined,
            trim_blocks=True, lstrip_blocks=True)
        self.draft = read_draft()

    def link(self, page, target):
        """
        Return the address of *target* (a page or a file) for use on *page*.

        A page is named by its directory, and the front page is "".
        """
        is_file = "." in posixpath.basename(target)
        if not self.preview:
            return "/" + target + ("" if is_file or not target else "/")
        path = target if is_file else posixpath.join(target, "index.html")
        return posixpath.relpath(path, page or ".")

    def write(self, page, template, filename="index.html", **values):
        """
        Write *page* from a template.
        """
        def link(target):
            return self.link(page, target)

        directory = os.path.join(self.output, page)
        os.makedirs(directory, exist_ok=True)
        html = self.templates.get_template(template).render(
            link=link, page=page, site=SITE, github=GITHUB, draft=self.draft,
            site_code=SITE_CODE, site_summary=codes.summary(SITE_CODE), **values)
        with open(os.path.join(directory, filename), "w", encoding="utf-8") as handle:
            handle.write(html)

    def resolver(self, source, page):
        """
        Return a function that turns links in the document *source* into links on *page*.
        """
        def resolve(href):
            if re.match(r"[a-z]+:|#", href):
                return href
            path, hash_mark, anchor = href.partition("#")
            path = posixpath.normpath(posixpath.join(posixpath.dirname(source), path))
            if path in DOCUMENTS:
                return self.link(page, DOCUMENTS[path]) + hash_mark + anchor
            if not os.path.exists(os.path.join(REPOSITORY, path)):
                raise ValueError("{} links to '{}', which does not exist".format(source, href))
            return "{}/blob/main/{}".format(GITHUB, path) + hash_mark + anchor
        return resolve

    def build(self):
        """
        Write the whole site.
        """
        prepare_output(self.output)
        self.write("", "front.html", code=FRONT_CODE, stages=codes.describe(FRONT_CODE),
                   letters=codes.LETTERS, words=codes.WORDS,
                   examples=[(code, codes.summary(code)) for code in EXAMPLES])
        self.write("", "missing.html", filename="404.html")
        for source, page in DOCUMENTS.items():
            document = documents.Document(read_source(source), self.resolver(source, page))
            self.write(page, "document.html", document=document, source=source)
        for code in codes.all_codes():
            address = "{}/{}".format(SITE, code)
            self.write(code, "code.html", code=code, stages=codes.describe(code),
                       summary=codes.summary(code), notes=codes.notes(code),
                       readme_line=codes.readme_line(code),
                       badge=codes.badge_markdown(code, address))
        for name in ("style.css", "site.js", "favicon.svg", "favicon.ico", "apple-touch-icon.png"):
            shutil.copyfile(os.path.join(HERE, "static", name), os.path.join(self.output, name))
        shutil.copyfile(os.path.join(HERE, "static", "htaccess"),
                        os.path.join(self.output, ".htaccess"))


def prepare_output(output):
    """
    Empty the output directory, refusing if something else is in it.
    """
    marker = os.path.join(output, MARKER)
    if os.path.isdir(output) and os.listdir(output):
        if not os.path.exists(marker):
            raise ValueError("'{}' holds files that this tool did not write, "
                             "so it was not replaced".format(output))
        shutil.rmtree(output)
    os.makedirs(output, exist_ok=True)
    with open(marker, "w", encoding="utf-8"):
        pass


def read_source(source):
    """
    Return the text of a file in the repository.
    """
    with open(os.path.join(REPOSITORY, source), encoding="utf-8") as handle:
        return handle.read()


def read_draft():
    """
    Return the specification's draft, such as "Draft 2", or None if it is not one.
    """
    match = re.search(r"^Draft \d+$", read_source("docs/SPECIFICATION.md"), re.MULTILINE)
    return match.group(0) if match else None


def main():
    """
    Build the site from the command line.
    """
    parser = argparse.ArgumentParser(description="Build the DITD codes web site.")
    parser.add_argument("--output", default=os.path.join(HERE, "output"),
                        help="directory to write (default: output, beside this script)")
    parser.add_argument("--preview", action="store_true",
                        help="make links that work when the files are opened without a web server")
    options = parser.parse_args()
    try:
        Site(options.output, options.preview).build()
    except (OSError, ValueError, jinja2.TemplateError) as error:
        sys.exit("The site could not be built: {}".format(error))
    print("Site written to {}".format(options.output))


if __name__ == "__main__":
    main()
