import random
import time
import numpy as np
import matplotlib.pyplot as plt


def kmeans(points, centroids, eps):
    k = len(centroids)
    snapshots = []
    iters = 0

    while True:
        iters += 1

        dists = np.linalg.norm(points[:, None, :] - centroids[None, :, :], axis=2)
        labels = np.argmin(dists, axis=1)

        snapshots.append((labels.copy(), centroids.copy()))

        new_centroids = np.array([
            points[labels == i].mean(axis=0) if np.any(labels == i) else centroids[i]
            for i in range(k)
        ])

        if np.allclose(new_centroids, centroids, atol=eps):
            centroids = new_centroids
            break
        centroids = new_centroids

    return labels, centroids, iters, snapshots


seed = int(time.time())
random.seed(seed)
np.random.seed(seed)

k = random.randint(2, 5)
points = np.random.uniform(-10, 10, size=(100, 2))
centroids = np.random.uniform(-10, 10, size=(k, 2))

labels, final_centroids, iters, snapshots = kmeans(points, centroids, eps=1e-6)

fig, axes = plt.subplots(2, 2, figsize=(10, 10))
axes = axes.flatten()
cmap = plt.get_cmap('tab10', k)


def draw(ax, title, labels, cents):
    ax.set_title(title)
    ax.scatter(points[:, 0], points[:, 1], c=labels, cmap=cmap, s=30)
    ax.scatter(cents[:, 0], cents[:, 1], marker='x', s=120,
               color='black', linewidths=2)


draw(axes[0], 'Points', None, centroids)
draw(axes[1], 'Iteration 1', *snapshots[0])
draw(axes[2], 'Iteration 2', *snapshots[1])
draw(axes[3], f'Iteration {iters} (last)', *snapshots[-1])

plt.tight_layout()
print(f"iterations = {iters}")
print("centroids =")
print(final_centroids)
plt.show()