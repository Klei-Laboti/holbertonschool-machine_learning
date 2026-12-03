#!/usr/bin/env python3
"""Module that performs agglomerative clustering on a dataset."""
import scipy.cluster.hierarchy
import matplotlib.pyplot as plt


def agglomerative(X, dist):
    """Perform agglomerative clustering with Ward linkage.

    Displays the dendrogram of the hierarchy, with each cluster shown
    in a different color.

    Args:
        X: numpy.ndarray of shape (n, d) with the dataset.
        dist: maximum cophenetic distance allowed within a cluster.

    Returns:
        clss: numpy.ndarray of shape (n,) with the index of the cluster
            that each data point belongs to.
    """
    links = scipy.cluster.hierarchy.linkage(X, method='ward')
    clss = scipy.cluster.hierarchy.fcluster(links, t=dist,
                                            criterion='distance')

    scipy.cluster.hierarchy.dendrogram(links, color_threshold=dist)
    plt.show()

    return clss
