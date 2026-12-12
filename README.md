# Fatlib

Reusable scientific methods for [Fat](https://github.com/IMNOTAKAU/fat). Python 3.11+, standard library only. Install only when a study needs these methods.

```sh
python -m pip install https://github.com/IMNOTAKAU/fatlib/releases/download/v0.1.0/fatlib_bio-0.1.0-py3-none-any.whl
```

```python
from fatlib.statistics import summarize
from fatlib.survival import compare, restricted_mean, stratified

assert summarize([2, 3, 4])["median"] == 3
assert restricted_mean([(6, True), (8, True)], 10) == 7
```

Survival records are pairs of time and boolean event. False marks right censoring. Time must be nonnegative. At tied times, deaths are counted before censoring. `restricted_mean` integrates Kaplan–Meier survival to the supplied horizon, rejecting unsupported follow-up. `compare` and `stratified` use two-sided log-rank tests with tie-corrected variance, positive scores favoring the first arm. Independent observations and non-informative censoring are modeling assumptions.

Fat 0.6 supports `import Fatlib.Statistics` and `import Fatlib.Survival` at the start of a collection. See [the language guide](https://github.com/IMNOTAKAU/fat/blob/main/docs/language.md). Each adapter accepts one hash-pinned CSV. Neither inputs nor imports execute study-provided code.

Run `python -m unittest discover -s tests -v`. Contributions should include mathematical definitions, examples, boundary tests and independent checks. Study-specific code belongs in the researcher's repository. Apache 2.0.
