import pandas as pd

df = pd.read_excel('Library Book title List 2025-26 .xlsx', sheet_name=0, header=6)

print("Raw columns:", df.columns.tolist())
print("\nFirst row (header values):")
print(df.iloc[0])
print("\n" + "="*80)
print("\nActual data starting from row 1:")
for i in range(1, min(10, len(df))):
    print(f"\nBook {i}:")
    row = df.iloc[i]
    for col_name, value in row.items():
        print(f"  {col_name}: {value}")
