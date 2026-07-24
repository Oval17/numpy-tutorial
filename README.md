# NumPy Tutorial

A comprehensive hands-on NumPy tutorial organized into topic-wise files.

## Topics Covered

| File | Topic |
|------|-------|
| [`01-numpy-basics.py`](01-numpy-basics.py) | Array creation, attributes, reshaping |
| [`02-array-manipulation.py`](02-array-manipulation.py) | Reshape, stack, split, transpose, expand/squeeze dims |
| [`03-indexing-slicing.py`](03-indexing-slicing.py) | Basic indexing, slicing, fancy indexing, boolean indexing, `np.where` |
| [`04-math-statistics.py`](04-math-statistics.py) | Element-wise operations, ufuncs, aggregations, axis-wise ops, NaN-safe ops |
| [`05-broadcasting.py`](05-broadcasting.py) | Broadcasting rules, scalar/row/column broadcast, centering & standardization |
| [`06-linear-algebra.py`](06-linear-algebra.py) | Dot product, matrix multiplication, determinant, inverse, eigenvalues, solve linear systems, norms |
| [`07-random-sampling.py`](07-random-sampling.py) | `default_rng`, uniform/normal/integer distributions, shuffle, choice, seeding, distributions |
| [`08-file-io.py`](08-file-io.py) | Save/load `.npy`, `.npz`, compressed, CSV with `savetxt`/`loadtxt`/`genfromtxt` |
| [`09-advanced-topics.py`](09-advanced-topics.py) | Views vs copies, structured arrays, `vectorize`, meshgrid, `unique` |

## Quick Start

```bash
python hello-numpy.py
```

Each file is self-contained and can be run independently:

```bash
python 01-numpy-basics.py
python 06-linear-algebra.py
```

## Requirements

- Python 3.9+
- NumPy 2.x

```bash
pip install -r requirements.txt
```