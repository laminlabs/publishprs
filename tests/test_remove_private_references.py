import pytest
from publishprs.core import _remove_private_references


def _remove(body: str) -> str:
    return _remove_private_references(body, lambda repo: repo == "acme/private")


@pytest.mark.parametrize(
    "references",
    [
        "Addresses acme/private#12",
        "Addresses: https://github.com/acme/private/issues/1, https://github.com/acme/private/issues/2",
        "Resolves https://github.com/acme/private/issues/3",
        "Part of #14",
        "Internal PR: https://github.com/acme/private/pull/8",
        "Related [private PR](https://github.com/acme/private/pull/10).",
        "Partially addresses:\n\n- acme/private#9",
        "Addresses:\n\n- https://github.com/acme/private/issues/4\n- acme/private#5",
    ],
)
def test_removes_lines_that_only_link_private_issues(references):
    body = f"Sheets load faster.\n\n{references}\n\n### Screenshots\n\n- One"

    assert _remove(body) == "Sheets load faster.\n\n### Screenshots\n\n- One"


@pytest.mark.parametrize(
    "body",
    [
        "Fixes:\n\n- Sheets keep their sort order.",
        "Related to https://github.com/acme/public/pull/7",
        "Compare:\n\n- https://github.com/acme/public/pull/7",
        "    indented = True",
        "- The `#12` label is now visible.",
        "## 2026\n\nFixed",
    ],
)
def test_keeps_other_lines(body):
    assert _remove(body) == body


def test_keeps_heading_when_its_list_has_other_items():
    body = "Fixes:\n\n- acme/private#5\n- https://github.com/acme/public/issues/6"

    assert _remove(body) == "Fixes:\n\n- https://github.com/acme/public/issues/6"


@pytest.mark.parametrize("description", ["Faster exports", "- Faster exports"])
def test_keeps_short_description_above_a_private_link(description):
    assert _remove(f"{description}\n\nAddresses acme/private#12") == description
