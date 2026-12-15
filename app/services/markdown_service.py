import bleach
import markdown

ALLOWED_TAGS = {
    "p",
    "br",
    "hr",
    "strong",
    "b",
    "em",
    "i",
    "del",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "ul",
    "ol",
    "li",
    "a",
    "pre",
    "code",
    "blockquote",
    "table",
    "thead",
    "tbody",
    "tr",
    "th",
    "td",
    "input",
    "label",
    "span",
}

ALLOWED_ATTRIBUTES = {
    "a": ["href", "title"],
    "code": ["class"],
    "pre": ["class"],
    "ol": ["start"],
    "li": ["class"],
    "ul": ["class"],
    "input": ["type", "checked", "disabled"],
    "label": ["class"],
    "span": ["class"],
    "th": ["align"],
    "td": ["align"],
}


def render_markdown(content: str) -> str:
    """Convert markdown text to sanitized HTML."""
    if not content:
        return ""

    raw_html = markdown.markdown(
        content,
        extensions=[
            "extra",
            "sane_lists",
            "fenced_code",
            "tables",
            "pymdownx.tasklist",
        ],
    )

    return bleach.clean(
        raw_html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        protocols={"http", "https", "mailto"},
        strip=True,
    )
