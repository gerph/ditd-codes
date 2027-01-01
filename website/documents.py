"""
Convert the repository's Markdown documents to HTML for the web site.
"""

import re

from markdown_it import MarkdownIt


def slug(text):
    """
    Return the anchor that GitHub gives a heading, so links work in both places.
    """
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


class Document:
    """
    A converted document: its title, the body below it, and its second-level headings.
    """

    def __init__(self, source, resolve):
        """
        Convert the Markdown in *source*.

        Each link's address is passed through *resolve*, which returns the
        address to use on the site.
        """
        markdown = MarkdownIt("commonmark", {"html": False}).enable("table")
        markdown.add_render_rule("table_open", _table_open)
        markdown.add_render_rule("table_close", _table_close)
        tokens = markdown.parse(source)

        self.title = None
        self.headings = []
        for index, token in enumerate(tokens):
            if token.type == "heading_open":
                self._add_heading(token, tokens[index + 1])
            for child in token.children or ():
                if child.type == "link_open":
                    child.attrSet("href", resolve(child.attrGet("href")))
        if self.title is None or tokens[0].tag != "h1":
            raise ValueError("The document does not start with a top-level heading")
        # The title is the first three tokens: its start, its text and its end.
        self.body = markdown.renderer.render(tokens[3:], markdown.options, {})

    def _add_heading(self, token, inline):
        text = "".join(child.content for child in inline.children)
        anchor = slug(text)
        token.attrSet("id", anchor)
        if token.tag == "h1" and self.title is None:
            self.title = text
        elif token.tag == "h2":
            self.headings.append((anchor, text))


def _table_open(_renderer, _tokens, _index, _options, _env):
    # A wide table scrolls by itself, so that the page does not.
    return '<div class="table" tabindex="0"><table>\n'


def _table_close(_renderer, _tokens, _index, _options, _env):
    return "</table></div>\n"
