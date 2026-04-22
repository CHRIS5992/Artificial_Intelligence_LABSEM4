import numpy as np
import time

# ---------------- DATA ----------------
cities = np.array([
    [0.046, 4.006], [-0.454, -0.706], [0.181, 5.769], [0.739, 4.741],
    [-0.11, 5.179], [-0.235, 0.271], [-0.265, 5.257], [0.148, 5.131],
    [0.458, 5.164], [5.104, 4.02], [-0.117, -0.117], [0.034, -0.712],
    [-0.351, 4.836], [5.515, 5.466], [-0.301, 0.926], [5.411, 4.39],
    [-0.196, 4.268], [5.166, 5.488], [0.181, 4.677], [4.58, 4.845],
    [0.121, -0.957], [-0.272, 0.055], [0.79, 0.384], [-0.506, 0.157],
    [0.049, 5.484], [0.003, 4.883], [-0.232, -0.233], [-0.3, -0.146],
    [-0.862, -0.281], [4.76, 4.907], [5.406, 5.678], [4.964, 5.502],
    [5.172, 4.118], [-0.018, 5.782], [-1.31, 5.411], [4.942, 4.849],
    [-0.007, -0.529], [5.369, 5.086], [4.261, 4.64], [-0.404, 4.749],
    [4.447, 4.402], [0.733, -0.113], [4.336, 5.098], [5.162, 4.807],
    [4.662, 5.306], [0.044, 4.85], [4.77, 5.529], [-0.575, 0.188],
    [0.248, -0.069], [0.324, 0.762]
])

k = 3

# ---------------- HELPERS ----------------
def assign_clusters(cities, centers):
    distances = np.linalg.norm(cities[:, None] - centers, axis=2)
    return np.argmin(distances, axis=1)

def compute_cluster_ssd(cities, centers, labels):
    ssd_list = []
    for i in range(len(centers)):
        pts = cities[labels == i]
        ssd = np.sum((pts - centers[i])**2)
        ssd_list.append(ssd)
    return ssd_list

# ---------------- GRADIENT DESCENT ----------------
def gradient_descent(cities, k, lr=0.1, max_iter=100, tol=1e-4):
    centers = cities[np.random.choice(len(cities), k, replace=False)]
    start = time.time()

    for it in range(max_iter):
        old_centers = centers.copy()
        labels = assign_clusters(cities, centers)

        for i in range(k):
            pts = cities[labels == i]
            if len(pts) > 0:
                grad = 2 * (centers[i] - np.mean(pts, axis=0))
                centers[i] -= lr * grad

        if np.linalg.norm(centers - old_centers) < tol:
            break

    end = time.time()

    labels = assign_clusters(cities, centers)
    ssd_list = compute_cluster_ssd(cities, centers, labels)

    return centers, labels, ssd_list, sum(ssd_list), it+1, end-start

# ---------------- NEWTON METHOD ----------------
def newton_method(cities, k, max_iter=10, tol=1e-4):
    centers = cities[np.random.choice(len(cities), k, replace=False)]
    start = time.time()

    for it in range(max_iter):
        old_centers = centers.copy()
        labels = assign_clusters(cities, centers)

        for i in range(k):
            pts = cities[labels == i]
            if len(pts) > 0:
                # Newton update → directly mean
                centers[i] = np.mean(pts, axis=0)

        if np.linalg.norm(centers - old_centers) < tol:
            break

    end = time.time()

    labels = assign_clusters(cities, centers)
    ssd_list = compute_cluster_ssd(cities, centers, labels)

    return centers, labels, ssd_list, sum(ssd_list), it+1, end-start

# ---------------- RUN ----------------
gd_centers, gd_labels, gd_ssd_list, gd_total, gd_iter, gd_time = gradient_descent(cities, k)
nr_centers, nr_labels, nr_ssd_list, nr_total, nr_iter, nr_time = newton_method(cities, k)

# ---------------- PRINT OUTPUT ----------------
print(f"\n--- Gradient Descent (First Order) (Converged in {gd_iter} iterations) ---")
for i in range(k):
    print(f"  Airport {i+1}: ({gd_centers[i][0]:.3f}, {gd_centers[i][1]:.3f})  |  Cities: {np.sum(gd_labels==i)}  |  SSD: {gd_ssd_list[i]:.3f}")
print(f"  Total SSD: {gd_total:.3f}")

print(f"\n--- Newton Raphson (Second Order / Hessian) (Converged in {nr_iter} iterations) ---")
for i in range(k):
    print(f"  Airport {i+1}: ({nr_centers[i][0]:.3f}, {nr_centers[i][1]:.3f})  |  Cities: {np.sum(nr_labels==i)}  |  SSD: {nr_ssd_list[i]:.3f}")
print(f"  Total SSD: {nr_total:.3f}")

print("\n--- Comparison ---")
print("  Method                              Iterations    Total SSD   Time (s)")
print(f"  Gradient Descent                    {gd_iter:10d}    {gd_total:10.3f}    {gd_time:8.3f}")
print(f"  Newton Raphson                     {nr_iter:10d}    {nr_total:10.3f}    {nr_time:8.3f}")