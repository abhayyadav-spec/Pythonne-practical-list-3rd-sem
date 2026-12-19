# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 4 | Question: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)
# 120 daily values for 4 stores/cities, reshaped to 30 days x 4 stores.
values = np.random.randint(100, 1000, size=120).astype(float)
matrix = values.reshape(30, 4)
weekly_view = matrix.reshape(3, 10, 4)

# Introduce invalid values to demonstrate median replacement.
matrix[2, 1] = np.nan
matrix[15, 3] = np.nan

print("30 x 4 matrix:\n", matrix)
print("\nWeekly view shape:", weekly_view.shape)
print("Row-wise totals:", np.nansum(matrix, axis=1))
print("Column-wise totals:", np.nansum(matrix, axis=0))
print("Column means:", np.nanmean(matrix, axis=0))
print("Column standard deviations:", np.nanstd(matrix, axis=0))
print("Store with maximum overall total (index):", np.nanargmax(np.nansum(matrix, axis=0)))

print("\nWeek 1, Store 1 values:", weekly_view[0, :, 0])
print("Days 11-20, Store 2:", matrix[10:20, 1])

valid_values = matrix[~np.isnan(matrix)]
threshold = np.percentile(valid_values, 90)
outliers = matrix[matrix > threshold]
print("\n90th percentile threshold:", threshold)
print("Outliers above 90th percentile:", outliers)

# Broadcasting: percentage share of each store's daily total.
row_totals = np.nansum(matrix, axis=1, keepdims=True)
shares = np.divide(matrix, row_totals, out=np.zeros_like(matrix), where=row_totals != 0) * 100
print("\nPercentage share matrix:\n", np.round(shares, 2))

# Replace NaN values with the median of their respective store/column.
for column in range(matrix.shape[1]):
    median = np.nanmedian(matrix[:, column])
    missing = np.isnan(matrix[:, column])
    matrix[missing, column] = median
print("\nMatrix after replacing invalid values with column medians:\n", matrix)
