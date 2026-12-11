# install with : pip install scikit-learn

# Good example of a Decision Tree
# https://scikit-learn.org/stable/auto_examples/tree/plot_unveil_tree_structure.html

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import MeanShift, estimate_bandwidth
from sklearn.datasets import make_blobs
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC

# https://scikit-learn.org/stable/auto_examples/cluster/plot_mean_shift.html
def PlotClusters():
    centers = [[1, 1], [-4, -4], [2, -2]]
    X, _ = make_blobs(n_samples=10000, centers=centers, cluster_std=0.9)

    # The following bandwidth can be automatically detected using
    bandwidth = estimate_bandwidth(X, quantile=0.2, n_samples=500)

    ms = MeanShift(bandwidth=bandwidth, bin_seeding=True)
    ms.fit(X)
    labels = ms.labels_
    cluster_centers = ms.cluster_centers_

    labels_unique = np.unique(labels)
    n_clusters_ = len(labels_unique)

    print("number of estimated clusters : %d" % n_clusters_)

    plt.figure(1)
    plt.clf()

    colors = ["#dede00", "#377eb8", "#f781bf"]
    markers = ["x", "o", "^"]

    for k, col in zip(range(n_clusters_), colors):
        my_members = labels == k
        cluster_center = cluster_centers[k]
        plt.plot(X[my_members, 0], X[my_members, 1], markers[k], color=col)
        plt.plot(
            cluster_center[0],
            cluster_center[1],
            markers[k],
            markerfacecolor=col,
            markeredgecolor="k",
            markersize=14,
        )
    plt.title("Estimated number of clusters: %d" % n_clusters_)
    plt.show()
    pass

# Many others
# https://medium.com/@myexamcloud123/10-real-case-study-examples-of-scikit-learn-76ad498df096
def ImageClassification():
    # Load dataset
    data = pd.read_csv('./PythonModules/mnist_test.csv')

    # Define features and target
    X = data.drop('label', axis=1)
    y = data['label']

    # Split data into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    # Build and train KNN model
    model = KNeighborsClassifier()
    model.fit(X_train, y_train)

    # Make predictions on test set
    predictions = model.predict(X_test)

    # Evaluate model performance using accuracy score
    print(accuracy_score(y_test, predictions))

    pass

# Scikit-Learn's SVC (Support Vector Classifier)
# https://www.geeksforgeeks.org/machine-learning/understanding-scikit-learns-svc-decision-function-and-predict/
def MovieReviews():
    # Load dataset
    data = pd.read_csv('./PythonModules/movie_reviews.csv')

    # Define features and target
    X = data['review']
    y = data['sentiment']

    # Convert text data to numerical features
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(X)

    # Split data into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    # Build and train SVM model
    model = SVC()
    model.fit(X_train, y_train)

    # Make predictions on test set
    predictions = model.predict(X_test)
    print("Predicted class labels:", predictions)

    pass

if __name__ == "__main__":
    PlotClusters()
    ImageClassification()
    MovieReviews()
    pass