# NumPy learning guide

NumPy provides the `ndarray`, a homogeneous n-dimensional array for numerical work. “Homogeneous” means array elements share a data type. Import the library by convention as `np`.

## 1. Create arrays and inspect them

```python
import numpy as np

a = np.array([1, 2, 3])
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(a.ndim, a.shape, a.dtype)
print(matrix.ndim, matrix.shape, matrix.size)
```

- `np.array(data)` creates an array from nested sequences.
- `ndim` is the number of axes.
- `shape` gives the length along each axis; a 2-by-3 matrix has shape `(2, 3)`.
- `size` counts elements; `dtype` describes their stored type.
- `itemsize` is bytes per element; `nbytes` is total array storage.

Use `dtype=` when a specific representation is needed, such as `np.array([1, 2], dtype=np.float32)`.

## 2. Initialize arrays

Common constructors include `np.zeros(shape)`, `np.ones(shape)`, `np.full(shape, value)`, and `np.arange(start, stop, step)`. The `stop` value of arange is excluded. `np.linspace(start, stop, count)` instead chooses a fixed number of evenly spaced values including the endpoints by default.

```python
zeros = np.zeros((2, 3), dtype=int)
grid = np.arange(12).reshape(3, 4)
samples = np.linspace(0, 1, 5)
```

`reshape` rearranges dimensions without changing the number of elements. The requested shape must have the same product as the original shape.

## 3. Index and slice

Indexing starts at zero, like Python lists. For a 2-D array, write `array[row, column]`. A colon selects a range or all entries along an axis.

```python
a = np.array([[1, 2, 3], [4, 5, 6]])
a[1, 2]       # 6
a[0, :]       # first row
a[:, 1]       # second column
a[:, 0:2]     # first two columns
```

Slices usually return a **view** of the original data. Changing the slice can change the original array. Use `copy()` when you need independent data:

```python
view = a[:, :2]
independent = a[:, :2].copy()
```

## 4. Vectorized operations and broadcasting

Arithmetic with arrays is usually element-wise:

```python
x = np.array([1, 2, 3])
x + 10
x * x
x ** 2
```

Broadcasting lets NumPy combine compatible shapes without manually repeating data. Dimensions are compatible when they match or one of them is 1, comparing from the rightmost dimension. For example, an array of shape `(3, 1)` and one of shape `(1, 4)` produce a result of shape `(3, 4)`.

Matrix multiplication is different from element-wise multiplication. Use `@` or `np.matmul` for matrix products. Use `np.sum`, `np.mean`, `np.min`, and `np.max` for reductions; pass `axis=0` to reduce down rows for each column, or `axis=1` to reduce across columns for each row.

## 5. Boolean masks and selecting values

Comparisons produce a Boolean array. Use it as a mask to select matching elements:

```python
scores = np.array([52, 81, 93, 67])
passed = scores >= 70
scores[passed]
```

For multiple conditions, use element-wise logical operators: `&` for and, `|` for or, and `~` for not. Put each comparison in parentheses, for example `(scores >= 70) & (scores < 90)`.

## 6. Reshape and combine arrays

`reshape` changes the view of an array when possible. `np.concatenate` joins arrays along an existing axis; `np.vstack` and `np.hstack` provide vertical and horizontal stacking. The non-joined dimensions must match.

```python
left = np.array([[1, 2], [3, 4]])
right = np.array([[5, 6], [7, 8]])
np.concatenate((left, right), axis=0)
```

Use `axis=0` to add rows and `axis=1` to add columns. Check `shape` whenever a reshape, transpose, or stack gives an unexpected result.

## 7. Random numbers and reproducibility

Use the modern random generator interface:

```python
rng = np.random.default_rng(seed=42)
integers = rng.integers(0, 10, size=5)
uniform = rng.random(size=5)
normal = rng.normal(loc=0, scale=1, size=1000)
```

A seed makes a pseudo-random sequence repeatable, which helps when learning or debugging. A normal distribution is described by its mean (`loc`) and standard deviation (`scale`). Plot or summarize generated values to understand a distribution; a sample is not guaranteed to match the population exactly.

## Common mistakes

- **Wrong shape:** inspect `array.shape` before indexing or combining arrays.
- **Row/column confusion:** remember the order is `array[row, column]`.
- **Unexpected shared changes:** slices can be views; call `copy()` for independent data.
- **Shape mismatch:** use broadcasting rules or reshape intentionally instead of relying on guesswork.
- **Ambiguous truth values:** array comparisons produce many booleans. Use `np.any(mask)` or `np.all(mask)` when a single Python boolean is needed.
- **Random results differ:** create and reuse a generator with a fixed seed when you need reproducibility.

## Practice

1. Create a 3-by-4 array containing 1 through 12 and print its shape, element count, and data type.
2. Select values greater than the array's mean using a Boolean mask.
3. Add a column vector to a row vector and predict the broadcasted shape.
4. Generate 1,000 normal samples with a fixed seed and compare their sample mean and standard deviation to the requested parameters.
