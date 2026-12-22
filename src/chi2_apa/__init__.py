"""Chi-square test of independence with an APA-style write-up."""
from dataclasses import dataclass
from math import sqrt

from scipy.stats import chi2_contingency

__all__ = ["Chi2Result", "chi2_apa"]


@dataclass(frozen=True)
class Chi2Result:
    chi2: float
    df: int
    n: int
    p: float
    effect: float
    effect_name: str
    low_expected: float  # share of cells with an expected count below 5
    min_expected: float

    @property
    def text(self) -> str:
        p = "p < .001" if self.p < 0.001 else "p = " + _strip(self.p, 3)
        return (
            f"\u03c7\u00b2({self.df}, N = {self.n}) = {self.chi2:.2f}, "
            f"{p}, {self.effect_name} = {_strip(self.effect, 2)}"
        )

    @property
    def assumption_ok(self) -> bool:
        """At most 20% of expected counts below 5, and none below 1."""
        return self.low_expected <= 0.20 and self.min_expected >= 1

    def __str__(self) -> str:
        return self.text


def _strip(value: float, places: int) -> str:
    out = f"{value:.{places}f}"
    return out[1:] if out.startswith("0.") else out


def chi2_apa(table, correction: bool = False) -> Chi2Result:
    """Test a contingency table of observed counts (rows by columns)."""
    rows = [list(r) for r in table]
    if len(rows) < 2 or len(rows[0]) < 2 or any(len(r) != len(rows[0]) for r in rows):
        raise ValueError("table must be rectangular, at least 2 x 2")
    chi2, p, df, expected = chi2_contingency(rows, correction=correction)
    n = sum(map(sum, rows))
    k = min(len(rows), len(rows[0]))
    cells = [float(e) for row in expected for e in row]
    return Chi2Result(
        float(chi2), int(df), int(n), float(p), sqrt(float(chi2) / (n * (k - 1))),
        "\u03c6" if len(rows) == len(rows[0]) == 2 else "Cram\u00e9r's V",
        sum(e < 5 for e in cells) / len(cells), min(cells),
    )
