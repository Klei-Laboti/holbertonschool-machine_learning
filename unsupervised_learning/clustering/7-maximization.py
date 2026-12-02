#!/usr/bin/env python3
"""Maximization step of the EM algorithm of a Gaussian mixture."""
import numpy as np


def maximization(X, g):
    """Refit every cluster to the points it softly owns.

    Each point contributes to a cluster in proportion to its
    posterior, so the new prior is the share of total responsibility
    a cluster holds, the new mean is the weighted average of the
    points, and the new covariance is their weighted spread around
    that mean.

    Args:
        X: numpy.ndarray of shape (n, d) holding the data set.
        g: numpy.ndarray of shape (k, n) holding the posterior
            probability of each point under each cluster.

    Returns:
        pi, m, S where pi has shape (k,) and holds the updated
        priors, m has shape (k, d) and holds the updated means, and S
        has shape (k, d, d) and holds the updated covariances, or
        None, None, None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None
    if not isinstance(g, np.ndarray) or g.ndim != 2:
        return None, None, None

    n, d = X.shape
    k = g.shape[0]

    if g.shape[1] != n:
        return None, None, None
    if not np.all(np.isclose(np.sum(g, axis=0), 1)):
        return None, None, None

    responsibility = np.sum(g, axis=1)
    pi = responsibility / n
    m = (g @ X) / responsibility[:, None]

    S = np.zeros((k, d, d))

    i = 0
    while i < k:
        deviation = X - m[i]
        S[i] = (g[i] * deviation.T) @ deviation / responsibility[i]
        i += 1

    return pi, m, S
