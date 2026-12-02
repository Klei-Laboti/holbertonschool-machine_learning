#!/usr/bin/env python3
"""K-means clustering written with numpy alone."""
import numpy as np


def kmeans(X, k, iterations=1000):
    """Partition a dataset into k clusters with Lloyd's algorithm.

    Centroids start at random points inside the bounding box of the
    data. Each round assigns every sample to its nearest centroid and
    then moves each centroid to the mean of what it captured. An empty
    cluster is given a fresh random position. The run stops early once
    the centroids stop moving.

    Args:
        X: numpy.ndarray of shape (n, d) holding the dataset, where n
            is the number of data points and d the number of
            dimensions.
        k: positive integer, the number of clusters.
        iterations: positive integer, the maximum number of rounds.

    Returns:
        C, clss where C is a numpy.ndarray of shape (k, d) with the
        centroid means and clss a numpy.ndarray of shape (n,) with the
        index of the centroid each point belongs to, or None, None on
        failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if isinstance(k, bool) or not isinstance(k, (int, np.integer)):
        return None, None
    if k <= 0:
        return None, None
    if isinstance(iterations, bool):
        return None, None
    if not isinstance(iterations, (int, np.integer)) or iterations <= 0:
        return None, None

    n, d = X.shape
    low = X.min(axis=0)
    high = X.max(axis=0)
    C = np.random.uniform(low, high, size=(k, d))

    clss = np.argmin(np.linalg.norm(X[:, None] - C, axis=2), axis=1)

    while iterations > 0:
        iterations -= 1
        C_prev = C.copy()

        i = 0
        while i < k:
            members = X[clss == i]
            if members.size == 0:
                C[i] = np.random.uniform(low, high, size=d)
            else:
                C[i] = members.mean(axis=0)
            i += 1

        clss = np.argmin(np.linalg.norm(X[:, None] - C, axis=2), axis=1)

        if np.array_equal(C, C_prev):
            return C, clss

    return C, clss
