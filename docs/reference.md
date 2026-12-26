# Reference

## chi2_apa(table, correction=False)

Runs the test and returns a `Chi2Result`.

**table**
: Observed counts, as a list of rows. NumPy arrays work too. The table must be rectangular and at least 2 × 2.

**correction**
: Set to `True` to use Yates' continuity correction. It only affects 2 × 2 tables.

**ValueError** is raised when:

- the table is smaller than 2 × 2, or its rows have different lengths
- a count is negative
- a whole row or column is zero, because its expected counts would be zero

```{doctest}
>>> chi2_apa([[1, 2]])
Traceback (most recent call last):
    ...
ValueError: table must be rectangular, at least 2 x 2
```

## Chi2Result

Results cannot be changed after they are created. `print(result)` shows `text`.

| Attribute | Type | Meaning |
|---|---|---|
| `text` | `str` | The result in APA style |
| `chi2` | `float` | Chi-square statistic |
| `df` | `int` | Degrees of freedom |
| `n` | `int` | Total count |
| `p` | `float` | *p* value, not rounded |
| `effect` | `float` | φ for 2 × 2 tables, otherwise Cramér's V |
| `effect_name` | `str` | `"φ"` or `"Cramér's V"` |
| `low_expected` | `float` | Share of cells with an expected count below 5, from 0 to 1 |
| `min_expected` | `float` | Smallest expected count |
| `assumption_ok` | `bool` | `True` if `low_expected` is at most 0.20 and `min_expected` is at least 1 |

```{doctest}
>>> result = chi2_apa([[30, 10], [10, 30]])
>>> result.chi2, result.df, result.n
(20.0, 1, 80)
>>> result.assumption_ok
True
```

The calculation uses [`scipy.stats.chi2_contingency`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html).
