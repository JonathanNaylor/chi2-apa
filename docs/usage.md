# Run a test

Use a chi-square test of independence when you have two categorical variables and want to know whether they are related. An example is whether the way students study is related to whether they passed.

## Start from counts

Give the function a table of counts. Each inner list is one row.

| | Passed | Did not pass |
|---|---|---|
| **Studied in a group** | 30 | 10 |
| **Studied alone** | 10 | 30 |

```{doctest}
>>> result = chi2_apa([[30, 10], [10, 30]])
>>> print(result)
χ²(1, N = 80) = 20.00, p < .001, φ = .50
```

Use the number of people, not percentages or averages. Leave out the row and column totals, because they would be counted as extra groups.

## Start from raw data

If your data has one row per person, let pandas count for you:

```python
import pandas as pd
from chi2_apa import chi2_apa

data = pd.read_csv("survey.csv")
table = pd.crosstab(data["study_method"], data["passed"])

print(chi2_apa(table.values))
```

Pass `table.values`, not `table` itself.

## Larger tables

Tables can have any number of rows and columns. The effect size changes from φ to Cramér's V when the table is larger than 2 × 2.

```{doctest}
>>> print(chi2_apa([[30, 20, 25], [25, 30, 20]]))
χ²(2, N = 150) = 3.01, p = .222, Cramér's V = .14
```

## Yates' correction

For 2 × 2 tables, some courses ask for Yates' continuity correction. It is off by default.

```{doctest}
>>> print(chi2_apa([[30, 10], [10, 30]], correction=True))
χ²(1, N = 80) = 18.05, p < .001, φ = .48
```

The effect size is worked out from the corrected value too, so it is slightly smaller. SciPy applies the correction by default, so its result for a 2 × 2 table will differ unless you set the same option in both.
