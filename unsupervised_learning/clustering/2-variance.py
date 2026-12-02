#!/usr/bin/env python3
"""Total intra-cluster variance of a clustering."""
import numpy as np


def variance(X, C):
    """Sum the squared distance of every point to its nearest centroid.

    The result measures how tightly the clusters hold their members.
    It drops as centroids are added, which is what the elbow method
    reads.

    Args:
        X: numpy.ndarray of shape (n, d) holding the data set.
        C: numpy.ndarray of shape (k, d) holding the centroid means.

    Returns:
        The total variance, or None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(C, np.ndarray) or C.ndim != 2:
        return None
    if X.shape[1] != C.shape[1]:
        return None
    if C.shape[0] < 1:
        return None

    distances = np.linalg.norm(X[:, None] - C, axis=2)
    return np.sum(np.min(distances, axis=1) ** 2)
