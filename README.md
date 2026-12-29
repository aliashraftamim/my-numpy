# My NumPy Practice

A small collection of NumPy practice scripts covering the everyday array operations you reach for constantly: creating arrays, random matrices, reshaping, masking, transposing, matrix multiplication, and matrix inverse.

This is a learning / practice repository — each file is a short standalone script that builds a few arrays and prints the result.

## What's inside

- **`main.py`** — Random matrices and reductions: a 5×5 random matrix with its max/min, a 10×10 identity matrix with 10s on the diagonal, sums of random 3×3 matrices, replacing zeros in a random integer matrix with `99999` via boolean masking, reshaping `arange(100)` into a 10×10 grid, replacing odd numbers, doubling the grid, and printing it alongside its transpose.

- **`algo.py`** — Linear-algebra basics: matrix multiplication with `np.dot`, transposing a matrix, and computing the inverse of a 2×2 matrix with `np.linalg.inv`.

- **`thon.py`** — Array creation: a nested integer array, plus `np.zeros` and `np.ones` with explicit shapes and dtype.

## Tech stack

- Python

- NumPy

## Setup

```bash
git clone https://github.com/aliashraftamim/my-numpy.git
cd my-numpy
pip install numpy
```

## Run

```bash
python main.py
python algo.py
python thon.py
```

Each script prints its arrays/results to the terminal. Because `main.py` uses unseeded random values, its output is different on every run.

## Project structure

```text
.
├── main.py   # random matrices, masking, reshape, transpose
├── algo.py   # dot product, transpose, matrix inverse
└── thon.py   # array creation: array / zeros / ones
```
