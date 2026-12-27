# minmax-normalizer

Scale each feature column to the range [0, 1], mapping constant columns to zero.

## Python API

```python
from minmax_normalizer import solve
scaled_rows = solve(rows)
```

Pass a nonempty rectangular list of numeric rows. The function finds each column’s minimum and maximum in the supplied rows and returns a new list with the same shape.

```python
from minmax_normalizer import solve
print(solve([[1, 5], [2, 5], [3, 5]]))
 # [[0.0, 0.0], [0.5, 0.0], [1.0, 0.0]]
```

For machine-learning evaluation, fit scaling bounds on training data only to avoid leaking information from validation or test data. This helper scales the rows passed in one call.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
