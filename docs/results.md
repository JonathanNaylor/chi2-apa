# Read the result

Take this sentence as an example:

> χ²(1, N = 80) = 20.00, p < .001, φ = .50

| Part | Meaning |
|---|---|
| `1` | Degrees of freedom: (rows − 1) × (columns − 1) |
| `N = 80` | Number of people in the table |
| `20.00` | The chi-square statistic: how far the counts are from what you would expect if the variables were unrelated |
| `p < .001` | How likely a difference at least this large would be if the variables were unrelated |
| `φ = .50` | Effect size: how strong the relationship is, where 0 means none |

A small *p* value says there is evidence of a relationship. It does not say how strong it is, and it does not show that one variable causes the other. Report the effect size for strength.

## Check the assumptions

The test relies on **expected** counts that are not too small. The package follows a common rule: no more than 20% of cells may have an expected count below 5, and none may be below 1.

```{doctest}
>>> result = chi2_apa([[1, 2], [3, 1]])
>>> result.assumption_ok
False
>>> round(result.min_expected, 2)
1.29
```

If `assumption_ok` is `False`, consider Fisher's exact test, or combine categories if that makes sense for your question. The package still returns a result, so check this value yourself.

Two more points are not checked, because they depend on how you collected the data:

- **Each person is counted once.** For before-and-after answers from the same people, look at McNemar's test.
- **People are independent of each other.** Students from the same class, for example, may be more alike than a random sample.

## Write it up

Put the result inside a sentence that says what you found:

> Study method was related to passing, *χ²*(1, *N* = 80) = 20.00, *p* < .001, φ = .50. More students passed in the group-study condition (75%) than in the study-alone condition (25%).

Italicise *N*, *p* and *V* in your document, because the package returns plain text. Check your own style guide for the details.

There is a longer worked example in [how to interpret and report chi-square results](https://www.theacademicpapers.co.uk/blog/chi-square-test-results/).
