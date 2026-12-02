#!/usr/bin/env python3
"""Probability density of a multivariate Gaussian distribution."""
import numpy as np


def pdf(X, m, S):
    """Evaluate a Gaussian density at every point of a data set.

    The density of a point x is the normalising constant times the
    exponential of minus half the squared Mahalanobis distance between
    x and the mean. Working the whole data set at once keeps this to a
    few array operations.

    Args:
        X: numpy.ndarray of shape (n, d) holding the points whose
            density should be evaluated.
        m: numpy.ndarray of shape (d,) holding the mean.
        S: numpy.ndarray of shape (d, d) holding the covariance.

    Returns:
        numpy.ndarray of shape (n,) with the density of each point,
        floored at 1e-300, or None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(m, np.ndarray) or m.ndim != 1:
        return None
    if not isinstance(S, np.ndarray) or S.ndim != 2:
        return None

    d = X.shape[1]
    if m.shape[0] != d or S.shape[0] != d or S.shape[1] != d:
        return None

    determinant = np.linalg.det(S)
    inverse = np.linalg.inv(S)

    deviation = X - m
    exponent = -0.5 * np.sum(deviation @ inverse * deviation, axis=1)
    scale = 1 / np.sqrt(((2 * np.pi) ** d) * determinant)

    return np.maximum(scale * np.exp(exponent), 1e-300)
