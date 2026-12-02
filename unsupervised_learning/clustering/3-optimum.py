#!/usr/bin/env python3
"""Search a range of cluster counts by intra-cluster variance."""
import numpy as np

kmeans = __import__('1-kmeans').kmeans
variance = __import__('2-variance').variance


def optimum_k(X, kmin=1, kmax=None, iterations=1000):
    """Run K-means over a range of k and track how variance drops.

    Variance always falls as clusters are added, so the useful signal
    is the size of the drop. Reporting each result against the
    smallest cluster count makes the elbow easy to spot: once the
    gains flatten, extra clusters buy nothing.

    Args:
        X: numpy.ndarray of shape (n, d) holding the data set.
        kmin: positive integer, the smallest cluster count to check,
            inclusive.
        kmax: positive integer, the largest cluster count to check,
            inclusive.
        iterations: positive integer, the maximum number of K-means
            rounds.

    Returns:
        results, d_vars where results holds the K-means output of each
        cluster size and d_vars the variance difference against the
        smallest cluster size, or None, None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if isinstance(kmin, bool) or not isinstance(kmin, (int, np.integer)):
        return None, None
    if kmin <= 0:
        return None, None
    if kmax is None:
        kmax = X.shape[0]
    if isinstance(kmax, bool) or not isinstance(kmax, (int, np.integer)):
        return None, None
    if kmax <= kmin:
        return None, None
    if isinstance(iterations, bool):
        return None, None
    if not isinstance(iterations, (int, np.integer)) or iterations <= 0:
        return None, None

    results = []
    d_vars = []
    base = None

    k = kmin
    while k <= kmax:
        C, clss = kmeans(X, k, iterations)
        results.append((C, clss))
        var = variance(X, C)
        if base is None:
            base = var
        d_vars.append(base - var)
        k += 1

    return results, d_vars
