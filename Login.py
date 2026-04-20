import pandas as pd

# Create a small DataFrame
data = {
    'EmployeeID': [101, 102, 103, 104, 105],
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Department': ['HR', 'Finance', 'IT', 'Finance', 'HR'],
    'Salary': [50000, 60000, 55000, 60000, 52000],
    'Experience': [2, 5, 3, 5, 2]
}

df = pd.DataFrame(data)
filter=df[(df["Salary"] > 50000) & (df["Salary"] < 60000)]
df["Bonus"]=df["Salary"]+10000
print(df)