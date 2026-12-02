#!/usr/bin/env python3
"""K-means clustering through scikit-learn."""
import sklearn.cluster


def kmeans(X, k):
    """Cluster a data set into k groups with scikit-learn.

    Args:
        X: numpy.ndarray of shape (n, d) holding the dataset.
        k: the number of clusters.

    Returns:
        C, clss where C is a numpy.ndarray of shape (k, d) with the
        centroid means and clss a numpy.ndarray of shape (n,) with the
        index of the centroid each point belongs to.
    """
    model = sklearn.cluster.KMeans(n_clusters=k).fit(X)

    return model.cluster_centers_, model.labels_
