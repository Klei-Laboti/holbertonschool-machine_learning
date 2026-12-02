#!/usr/bin/env python3
"""Starting values used by a Gaussian Mixture Model."""
import numpy as np

kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """Build the priors, means and covariances a GMM starts from.

    The priors are spread evenly, the means come straight out of
    K-means so the mixture begins near a sensible partition, and each
    covariance starts as the identity matrix, which assumes round
    clusters of unit spread until the data says otherwise.

    Args:
        X: numpy.ndarray of shape (n, d) holding the data set.
        k: positive integer, the number of clusters.

    Returns:
        pi, m, S where pi has shape (k,) and holds the priors, m has
        shape (k, d) and holds the centroid means, and S has shape
        (k, d, d) and holds the covariance matrices, or
        None, None, None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None
    if isinstance(k, bool) or not isinstance(k, (int, np.integer)):
        return None, None, None
    if k <= 0:
        return None, None, None

    d = X.shape[1]
    pi = np.full((k,), 1 / k)
    m, _ = kmeans(X, k)
    S = np.tile(np.eye(d), (k, 1, 1))

    return pi, m, S
