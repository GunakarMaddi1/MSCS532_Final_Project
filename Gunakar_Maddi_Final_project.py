import time
import random
import numpy as np
import matplotlib.pyplot as plt

# Size of dataset (1 million elements)
size = 10**6

# Generate random data
# This simulates large input like real-world HPC workloads
data = [random.randint(1, 100) for _ in range(size)]

# Convert list to NumPy array
# NumPy uses optimized low-level operations (closer to HPC style)
np_data = np.array(data)

# 1. Random Access (Worst Case - Poor Locality)
def random_access(data):
    total = 0

    # Create random index order
    # This breaks cache efficiency
    indices = list(range(len(data)))
    random.shuffle(indices)

    # Access elements randomly
    for i in indices:
        total += data[i]

    return total


# 2. Sequential Access (Better Locality)
def sequential_access(data):
    total = 0

    # Access elements one by one in order
    # This improves spatial locality (cache-friendly)
    for value in data:
        total += value

    return total


# 3. NumPy Vectorized (Best Performance)
def numpy_optimized(np_data):

    # NumPy performs operations in C internally
    # This avoids Python loops and improves speed
    return np.sum(np_data)


# Benchmark Function
def benchmark(func, data, runs=3):
    times = []

    # Run multiple times for more stable results
    for _ in range(runs):
        start = time.time()
        func(data)
        end = time.time()

        times.append(end - start)

    # Return average execution time
    return sum(times) / len(times)


# Run benchmarks for all methods
random_time = benchmark(random_access, data)
sequential_time = benchmark(sequential_access, data)
numpy_time = benchmark(numpy_optimized, np_data)

# Print results to console
print("Random Access Time:", random_time)
print("Sequential Access Time:", sequential_time)
print("NumPy Optimized Time:", numpy_time)


# Visualization (Graph)

# Names of methods
methods = ['Random Access', 'Sequential', 'NumPy']

# Corresponding execution times
times = [random_time, sequential_time, numpy_time]

# Create bar graph
plt.figure()
plt.bar(methods, times)

# Label axes
plt.xlabel("Method")
plt.ylabel("Execution Time (seconds)")

# Title of graph
plt.title("Performance Comparison: Data Locality Optimization")

# Show graph
plt.show()