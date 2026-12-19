# Name: <Your Name> | Roll No: <Your Roll No> | Unit 4 | Q4.3
# NumPy Numerical Weather/Sales Matrix Analyzer
import numpy as np

np.random.seed(42)
flat = np.random.randint(10, 100, size=120).astype(float)  # 1D array of 120 values
data = flat.reshape(30, 4)          # 30 days x 4 stores
weekly = flat.reshape(3, 10, 4)     # 3 blocks x 10 days x 4 stores

print("Matrix shape:", data.shape, "| Weekly view shape:", weekly.shape)

# Row-wise / column-wise statistics
print("\nColumn-wise (per store):")
print("Sum :", data.sum(axis=0))
print("Mean:", data.mean(axis=0).round(2))
print("Std :", data.std(axis=0).round(2))
print("Day of max per store (argmax):", data.argmax(axis=0))
print("\nRow-wise (first 5 days) sum:", data.sum(axis=1)[:5])
print("Row-wise (first 5 days) mean:", data.mean(axis=1)[:5].round(2))

# Slicing
print("\nBlock 2, days 1-3, all stores:\n", weekly[1, :3, :])
print("Store 3 (column 2), first 7 days:", data[:7, 2])

# Boolean indexing: outliers above 90th percentile
p90 = np.percentile(data, 90)
outliers = data[data > p90]
print(f"\n90th percentile = {p90:.2f}")
print("Outliers:", outliers)

# Broadcasting
share = data / data.sum(axis=1, keepdims=True) * 100
print("\nPercentage share of each store per day (first 3 days):\n", share[:3].round(2))
with_tax = data * 1.18
print("Values with 18% tax (first 2 days):\n", with_tax[:2].round(2))

# Replace invalid values with median of valid ones
dirty = data.copy()
dirty[[2, 7, 15], [0, 1, 3]] = -1  # inject invalid values
valid_median = np.median(dirty[dirty >= 0])
dirty[dirty < 0] = valid_median
print("\nMedian used for replacement:", valid_median)
print("Invalid values left:", (dirty < 0).sum())
