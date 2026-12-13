"""Keep moxygen's type anchors when shadcn replaces the first H1."""

import re

from mkdocs.plugins import event_priority


_API_TITLE = re.compile(r"^\s*# [^\n]+ \{ #([a-zA-Z0-9_-]+) \}[ \t]*\n")


@event_priority(100)
def on_page_markdown(markdown, *, page, **kwargs):
    if not page.file.src_uri.startswith("reference/api/"):
        return markdown
    # The theme supplies the page title from the generated navigation.
    # Put the explicit id in the body before the theme removes the heading.
    return _API_TITLE.sub(r'<span id="\1"></span>\n', markdown, count=1)
