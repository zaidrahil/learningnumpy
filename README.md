# Learning NumPy

A beginner-friendly course with theory, explained code, and practice in each notebook. Follow the numbered sequence.

## Learning path

1. [Array foundations](notebooks/01-array-foundations.ipynb) — array creation, types, dimensions, shapes, indexing, and views.
2. [Array math and shapes](notebooks/02-array-math-and-shapes.ipynb) — vectorized operations, broadcasting, masks, matrix algebra, reductions, and stacking.
3. [Random sampling](notebooks/03-random-sampling.ipynb) — reproducible generators, distributions, shuffling, and train/test splits.

For broader reference, read the [NumPy theory guide](docs/learning-guide.md). The original raw notebooks are preserved in [archive/original-notes](archive/original-notes/).

## Setup

Install Python 3, NumPy, and Jupyter:

```bash
python -m pip install numpy jupyter
```

Start Jupyter from the repository folder. Run notebook cells from top to bottom because later cells may use values defined earlier.

## How to study

Each lesson explains the idea first, then describes the relevant functions and demonstrates them with small arrays. Predict the output before running the cell. Check `shape` and `dtype` when an operation gives an unexpected result.
