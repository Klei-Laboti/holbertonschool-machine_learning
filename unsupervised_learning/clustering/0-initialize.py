#!/usr/bin/env python3
"""Centroid initialization used by K-means clustering."""
import numpy as np


def initialize(X, k):
    """Place k centroids uniformly at random inside the data range.

    Each centroid is drawn independently along every dimension, with
    bounds taken column by column, so the points land inside the box
    that encloses the dataset.

    Args:
        X: numpy.ndarray of shape (n, d) holding the dataset, where n
            is the number of data points and d the number of
            dimensions.
        k: positive integer, the number of clusters.

    Returns:
        numpy.ndarray of shape (k, d) with the initialized centroids,
        or None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if isinstance(k, bool) or not isinstance(k, (int, np.integer)):
        return None
    if k <= 0:
        return None

    return np.random.uniform(X.min(axis=0), X.max(axis=0),
                             size=(k, X.shape[1]))
