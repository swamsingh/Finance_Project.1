import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression

print("Environment Works!")
print("NumPy:", np.array([1, 2, 3]))
print("Pandas DataFrame:\n", pd.DataFrame({"a":[1,2], "b":[3,4]}))

model = LinearRegression()
print("Scikit-Learn Model:", model)
