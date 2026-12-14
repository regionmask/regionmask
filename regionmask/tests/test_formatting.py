import pandas as pd

from regionmask.core import formatting
from regionmask.defined_regions import srex


def test_maybe_truncate() -> None:
    assert formatting.maybe_truncate("ß", 10) == "ß"
    assert formatting.maybe_truncate("abcdefghij", 8) == "abcde..."

    for max_length in range(-1, 4):
        assert formatting.maybe_truncate("abcdefghij", max_length) == "..."


def test_repr_srex() -> None:

    result = srex.__repr__()

    expected = """<regionmask.Regions 'SREX'>
Source:   Seneviratne et al., 2012 (https://www.ipcc.ch/site/assets/uploads/2...
overlap:  False

Regions:
 1 ALA       Alaska/N.W. Canada
 2 CGI     Canada/Greenl./Icel.
 3 WNA         W. North America
 4 CNA         C. North America
 5 ENA         E. North America
..  ..                      ...
22 EAS                  E. Asia
23 SAS                  S. Asia
24 SEA                S.E. Asia
25 NAU             N. Australia
26 SAU S. Australia/New Zealand

[26 regions]"""

    assert result == expected


def test_repr_html() -> None:
    with pd.option_context("display.notebook_repr_html", True, "display.max_rows", 4):
        html = srex._repr_html_()
        assert html == srex.to_dataframe()._repr_html_()
        assert html is not None
        assert "Alaska/N.W. Canada" in html
        assert "W. North America" not in html


def test_repr_html_disabled() -> None:
    with pd.option_context("display.notebook_repr_html", False):
        assert srex._repr_html_() is None


def test_display_metadata() -> None:

    expected = ["overlap:  False"]
    result = formatting._display_metadata(None, False)
    assert result == expected

    expected = ["Source:   source", "overlap:  True"]
    result = formatting._display_metadata("source", True)
    assert result == expected

    expected = ["Source:   to...", "overlap:  None"]
    result = formatting._display_metadata("to truncate", None, max_width=15)
    assert result == expected
