#!/usr/bin/env python3
"""Pick the cluster count of a GMM by Bayesian Information Criterion."""
import numpy as np

expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """Fit a mixture at every cluster count and score each by BIC.

    Likelihood alone always rewards more clusters, since a richer
    mixture can always hug the data more closely. BIC charges a
    penalty of p times the logarithm of n, where p counts the free
    parameters, so the winning model is the one whose extra clusters
    paid their way. The smallest BIC wins.

    Args:
        X: numpy.ndarray of shape (n, d) holding the data set.
        kmin: positive integer, the smallest cluster count to check,
            inclusive.
        kmax: positive integer, the largest cluster count to check,
            inclusive. None means as many clusters as data points.
        iterations: positive integer, the maximum number of EM rounds.
        tol: non-negative float, the EM tolerance.
        verbose: boolean, whether EM should report its progress.

    Returns:
        best_k, best_result, l, b where best_result is the tuple
        (pi, m, S) of the winning model and l and b hold the log
        likelihood and the BIC of every cluster count tested, or four
        None values on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None

    n, d = X.shape

    if isinstance(kmin, bool) or not isinstance(kmin, (int, np.integer)):
        return None, None, None, None
    if kmin <= 0:
        return None, None, None, None
    if kmax is None:
        kmax = n
    if isinstance(kmax, bool) or not isinstance(kmax, (int, np.integer)):
        return None, None, None, None
    if kmax <= kmin:
        return None, None, None, None
    if isinstance(iterations, bool):
        return None, None, None, None
    if not isinstance(iterations, (int, np.integer)) or iterations <= 0:
        return None, None, None, None
    if not isinstance(tol, (int, float, np.floating)) or tol < 0:
        return None, None, None, None
    if not isinstance(verbose, bool):
        return None, None, None, None

    tested = kmax - kmin + 1
    likelihoods = np.empty(tested)
    criteria = np.empty(tested)
    models = []

    k = kmin
    while k <= kmax:
        pi, m, S, _, likelihood = expectation_maximization(
            X, k, iterations, tol, verbose)
        if pi is None:
            return None, None, None, None

        parameters = (k - 1) + (k * d) + (k * d * (d + 1) / 2)
        index = k - kmin
        likelihoods[index] = likelihood
        criteria[index] = parameters * np.log(n) - 2 * likelihood
        models.append((pi, m, S))
        k += 1

    best = int(np.argmin(criteria))

    return kmin + best, models[best], likelihoods, criteria
