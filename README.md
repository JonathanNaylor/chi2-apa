# chi2-apa

Run a chi-square test of independence and get a sentence you can check and adapt for your results chapter.

```sh
pip install chi2-apa
```

```python
from chi2_apa import chi2_apa

r = chi2_apa([[30, 10], [10, 30]])
print(r)                # χ²(1, N = 80) = 20.00, p < .001, φ = .50
print(r.assumption_ok)  # True
```

- Reports φ for 2 × 2 tables and Cramér's V for larger ones.
- `assumption_ok` is False when more than 20% of expected counts are below 5, or any is below 1. Consider Fisher's exact test in that case.
- Yates' correction is off by default; pass `correction=True` to use it.
- In a manuscript, italicise *N*, *p* and *V*.

Background reading: [how to interpret and report chi-square results](https://www.theacademicpapers.co.uk/blog/chi-square-test-results/) by The Academic Papers UK, and the [SciPy documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html).

MIT licence.
