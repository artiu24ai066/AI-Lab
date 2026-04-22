import pandas as pd
import numpy as np
import random

data = pd.read_csv("cities.csv")
points = data[['x', 'y']].values

k = 3

def assign_clusters(points, centroids):
    clusters = [[] for _ in range(k)]
    for p in points:
        distances = [np.sum((p - c)**2) for c in centroids]
        idx = distances.index(min(distances))
        clusters[idx].append(p)
    return clusters

def compute_cost(clusters, centroids):
    cost = 0
    for i in range(k):
        for p in clusters[i]:
            cost += np.sum((p - centroids[i])**2)
    return cost


# Gradient Descent Method
def gradient_descent(points):
    centroids = points[random.sample(range(len(points)), k)]

    for _ in range(20):
        clusters = assign_clusters(points, centroids)
        for i in range(k):
            if len(clusters[i]) > 0:
                mean = np.mean(clusters[i], axis=0)
                # move slowly towards mean
                centroids[i] = centroids[i] - 0.1 * (centroids[i] - mean)

    clusters = assign_clusters(points, centroids)
    cost = compute_cost(clusters, centroids)
    return centroids, cost


# Newton Raphson Method
def newton_method(points):
    centroids = points[random.sample(range(len(points)), k)]

    for _ in range(20):
        clusters = assign_clusters(points, centroids)
        for i in range(k):
            if len(clusters[i]) > 0:
                # directly jump to mean
                centroids[i] = np.mean(clusters[i], axis=0)

    clusters = assign_clusters(points, centroids)
    cost = compute_cost(clusters, centroids)
    return centroids, cost

gd_centroids, gd_cost = gradient_descent(points)
nm_centroids, nm_cost = newton_method(points)

print("Gradient Descent Airports:")
print(gd_centroids)
print("GD Cost:", gd_cost)

print("\nNewton Method Airports:")
print(nm_centroids)
print("Newton Cost:", nm_cost)

if gd_cost < nm_cost:
    print("\nGradient Descent gives better result")
else:
    print("\nNewton Method gives better result")
