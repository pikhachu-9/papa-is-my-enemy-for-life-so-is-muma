import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [24, 27, 22, 32, 29],
    'City': ['Delhi', 'Mumbai', 'Chennai', 'Kolkata', 'Pune'],
    'Salary': [50000, 60000, 45000, 80000, 70000]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)


print("\nFirst 3 rows:")
print(df.head(3))

print("\nColumn names:", df.columns)

print("\nAge > 25:")
print(df[df['Age'] > 25])

df['Bonus'] = df['Salary'] * 0.10
print("\nDataFrame with Bonus column:")
print(df)

df.loc[df['Name'] == 'Eva', 'City'] = 'Bangalore'
print("\nUpdated City for Eva:")
print(df)

print("\nSorted by Salary:")
print(df.sort_values(by='Salary', ascending=False))

print("\nAverage Salary by City:")
print(df.groupby('City')['Salary'].mean())

df = df.drop(columns=['Bonus'])
print("\nAfter dropping Bonus column:")
print(df)
