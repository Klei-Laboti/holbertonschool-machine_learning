#!/usr/bin/env python3
"""Expectation step of the EM algorithm of a Gaussian mixture."""
import numpy as np

pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """Work out how strongly each cluster claims each data point.

    Every cluster scores a point by its prior times its density
    there. Dividing each score by the total over all clusters turns
    the scores into posterior probabilities that sum to one per
    point, which is what soft clustering means. Summing the logarithm
    of those totals gives the log likelihood of the whole data set.

    Args:
        X: numpy.ndarray of shape (n, d) holding the data set.
        pi: numpy.ndarray of shape (k,) holding the cluster priors.
        m: numpy.ndarray of shape (k, d) holding the centroid means.
        S: numpy.ndarray of shape (k, d, d) holding the covariances.

    Returns:
        g, l where g is a numpy.ndarray of shape (k, n) with the
        posterior probability of each point under each cluster and l
        the total log likelihood, or None, None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if not isinstance(pi, np.ndarray) or pi.ndim != 1:
        return None, None
    if not isinstance(m, np.ndarray) or m.ndim != 2:
        return None, None
    if not isinstance(S, np.ndarray) or S.ndim != 3:
        return None, None

    n, d = X.shape
    k = pi.shape[0]

    if k < 1 or n < 1:
        return None, None
    if m.shape != (k, d):
        return None, None
    if S.shape != (k, d, d):
        return None, None
    if not np.isclose(np.sum(pi), 1):
        return None, None

    weighted = np.zeros((k, n))

    i = 0
    while i < k:
        density = pdf(X, m[i], S[i])
        if density is None:
            return None, None
        weighted[i] = pi[i] * density
        i += 1

    total = np.sum(weighted, axis=0)
    g = weighted / total
    likelihood = np.sum(np.log(total))

    return g, likelihood
