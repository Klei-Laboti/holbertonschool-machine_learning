#!/usr/bin/env python3
"""Module that calculates a Gaussian Mixture Model using sklearn."""
import sklearn.mixture


def gmm(X, k):
    """Calculate a Gaussian Mixture Model of a dataset.

    Args:
        X: numpy.ndarray of shape (n, d) with the dataset.
        k: number of clusters.

    Returns:
        pi: numpy.ndarray of shape (k,) with the cluster priors.
        m: numpy.ndarray of shape (k, d) with the centroid means.
        S: numpy.ndarray of shape (k, d, d) with the covariance matrices.
        clss: numpy.ndarray of shape (n,) with the index of the cluster
            that each data point belongs to.
        bic: the Bayesian Information Criterion value of the model.
    """
    model = sklearn.mixture.GaussianMixture(n_components=k).fit(X)

    pi = model.weights_
    m = model.means_
    S = model.covariances_
    clss = model.predict(X)
    bic = model.bic(X)

    return pi, m, S, clss, bic
