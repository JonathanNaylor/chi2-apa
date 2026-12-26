# chi2-apa

A small Python package that runs a chi-square test of independence and writes the result in APA style.

```{doctest}
>>> from chi2_apa import chi2_apa
>>> print(chi2_apa([[30, 10], [10, 30]]))
χ²(1, N = 80) = 20.00, p < .001, φ = .50
```

## Install

You need Python 3.9 or later. SciPy is installed with the package.

```sh
pip install chi2-apa
```

## Where to go next

- [Run a test](usage.md): from raw survey answers to a finished sentence
- [Read the result](results.md): what each number means, and when not to trust it
- [Reference](reference.md): every argument, attribute and error

## About

chi2-apa is free and open source under the MIT licence. It was written by Jonathan Naylor at [The Academic Papers UK](https://www.theacademicpapers.co.uk/). The code is on [GitHub](https://github.com/JonathanNaylor/chi2-apa), where you can also report a problem.

```{toctree}
:hidden:

usage
results
reference
```
