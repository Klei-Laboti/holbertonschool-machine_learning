# Clustering

Unsupervised clustering written from scratch with numpy: K-means, Gaussian
Mixture Models, the Expectation-Maximization algorithm, and hierarchical
clustering.

## Requirements

- Ubuntu 20.04 LTS, python3 version 3.9
- numpy 1.25.2, sklearn 1.5.0, scipy 1.11.4
- Every file begins with the python3 shebang and ends with a new line
- Every file is executable
- Code follows pycodestyle 2.11.1
- Every module, class and function carries a docstring
- Unless a task says otherwise, the only allowed import is numpy as np
- Code should use the minimum number of operations

## Learning objectives

- What a cluster is, and what cluster analysis means
- Soft clustering against hard clustering
- K-means clustering and cluster variance
- The elbow method, and how to decide on the number of clusters
- Mixture models and the Gaussian Mixture Model
- The Expectation-Maximization algorithm, and how to implement it
- The Bayesian Information Criterion
- Hierarchical clustering, agglomerative clustering and Ward's method
- Cophenetic distance

## Tasks

| File | Task |
|---|---|
| 0-initialize.py | Initialize K-means centroids |

## Notes

The centroids in task 0 are drawn with a single call to numpy.random.uniform.
Passing the per-column minimum and maximum as vectors gives a different range
per dimension in one call, which is what a multivariate uniform means here,
and it avoids any loop.

## Author

Kleant Laboti
