# Learning NumPy

A practical introduction to NumPy arrays, indexing, vectorized math, and random sampling. Begin with the basics notebook and follow the guide in order.

## Learning path

1. [Core concepts and explanations](docs/learning-guide.md)
2. [Array basics](basics.ipynb)
3. [Creating and initializing arrays](Untitled.ipynb)
4. [Math operations and reshaping](mathsop_and_reornigaizing_.ipynb)
5. [Random sampling and distributions](random,sampling,distribution.ipynb)

The small `basics.py` file gives a quick script version of array creation.

## Setup

Install NumPy with `python -m pip install numpy`. In a notebook, import it as:

```python
import numpy as np
```

## What to focus on

An ndarray has a shape, a number of dimensions, and a data type. NumPy can apply an operation across an entire array, which is concise and often faster than writing a Python loop. Read the guide to learn how shape and broadcasting affect the result.

## Study routine

Read the explanation before running a cell. Predict the result, run it, inspect `shape` and `dtype`, then change the input. Keep each notebook's cells in order because later cells may use variables created earlier.
