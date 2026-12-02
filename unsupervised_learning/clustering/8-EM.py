#!/usr/bin/env python3
"""Expectation maximization of a Gaussian Mixture Model."""
import numpy as np

initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5, verbose=False):
    """Fit a Gaussian mixture by alternating the two EM steps.

    Starting from K-means means and identity covariances, each round
    first asks how strongly every cluster claims every point, then
    refits each cluster to what it claimed. The log likelihood climbs
    on every round, so the run stops once it stops climbing by more
    than the tolerance.

    Args:
        X: numpy.ndarray of shape (n, d) holding the data set.
        k: positive integer, the number of clusters.
        iterations: positive integer, the maximum number of rounds.
        tol: non-negative float, the smallest improvement in log
            likelihood worth another round.
        verbose: boolean, whether to report progress every ten rounds
            and at the end.

    Returns:
        pi, m, S, g, l holding the priors of shape (k,), the means of
        shape (k, d), the covariances of shape (k, d, d), the
        posteriors of shape (k, n) and the log likelihood, or five
        None values on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None, None
    if isinstance(k, bool) or not isinstance(k, (int, np.integer)):
        return None, None, None, None, None
    if k <= 0:
        return None, None, None, None, None
    if isinstance(iterations, bool):
        return None, None, None, None, None
    if not isinstance(iterations, (int, np.integer)) or iterations <= 0:
        return None, None, None, None, None
    if not isinstance(tol, (int, float, np.floating)) or tol < 0:
        return None, None, None, None, None
    if not isinstance(verbose, bool):
        return None, None, None, None, None

    pi, m, S = initialize(X, k)
    g, likelihood = expectation(X, pi, m, S)

    i = 0
    while i < iterations:
        if verbose and i % 10 == 0:
            print('Log Likelihood after {} iterations: {}'.format(
                i, round(likelihood, 5)))

        pi, m, S = maximization(X, g)
        g, updated = expectation(X, pi, m, S)
        i += 1

        if abs(updated - likelihood) <= tol:
            likelihood = updated
            break
        likelihood = updated

    if verbose:
        print('Log Likelihood after {} iterations: {}'.format(
            i, round(likelihood, 5)))

    return pi, m, S, g, likelihood
