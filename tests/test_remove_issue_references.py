import pytest
from publishprs.core import _remove_issue_references


@pytest.mark.parametrize(
    "references",
    [
        "Addresses acme/private#12",
        "Addresses: https://github.com/acme/private/issues/1, https://github.com/acme/private/issues/2",
        "Resolves https://github.com/acme/private/issues/3",
        "Part of #14",
        "Addresses:\n\n- https://github.com/acme/private/issues/4\n- acme/private#5",
    ],
)
def test_removes_lines_that_only_link_issues(references):
    body = f"Sheets load faster.\n\n{references}\n\n### Screenshots\n\n- One"

    assert (
        _remove_issue_references(body)
        == "Sheets load faster.\n\n### Screenshots\n\n- One"
    )


@pytest.mark.parametrize(
    "body",
    [
        "Fixes:\n\n- Sheets keep their sort order.",
        "Restores the filter that https://github.com/acme/public/pull/7 removed.",
        "- The `#12` label is now visible.",
        "## 2026\n\nFixed",
    ],
)
def test_keeps_other_lines(body):
    assert _remove_issue_references(body) == body
