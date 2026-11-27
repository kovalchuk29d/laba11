from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "sales_data.csv"

df = pd.read_csv(DATA_PATH, parse_dates=["date"])

print("=== Перші 5 рядків ===")
print(df.head())

print("\n=== Загальна інформація про DataFrame ===")
df.info()

print("\n=== Статистичні характеристики числових стовпців ===")
print(df.describe())


# Вибрати рядки, де store_id дорівнює 2 і quantity менше 3
filtered_df = df[(df["store_id"] == 2) & (df["quantity"] < 3)]
print("\n=== 1. Відфільтровані дані (store_id == 2 та quantity < 3) ===")
print(filtered_df)

# Відсортувати дані за стовпцем quantity у порядку спадання
sorted_df = df.sort_values(by="quantity", ascending=False)
print("\n=== 2. Сортування за quantity (спадання) ===")
print(sorted_df)

# Згрупувати дані за product_id та обчислити середню ціну (price)
grouped_df = df.groupby("product_id")["price"].mean().reset_index()
print("\n=== 3. Середня ціна (price) для кожного product_id ===")
print(grouped_df)

# Додати стовпець total_cost (добуток quantity та price)
df["total_cost"] = df["quantity"] * df["price"]
print("\n=== 4. Дані з новим стовпцем total_cost ===")
print(df.head())

# Видалити стовпець date
df = df.drop(columns=["date"])
print("\n=== 5. Дані після видалення стовпця date ===")
print(df.head())

# Замінити пропущені значення в стовпці quantity на 0
df["quantity"] = df["quantity"].fillna(0)
print("\n=== 6. Пропуски в quantity після заміни ===")
print(f"Кількість NaN у quantity: {df['quantity'].isna().sum()}")

# Зведена таблиця: рядки — store_id, стовпці — product_id, комірки — сума quantity
pivot_table = df.pivot_table(
    values="quantity",
    index="store_id",
    columns="product_id",
    aggfunc="sum",
    fill_value=0,
)
print("\n=== 7. Зведена таблиця (сумарна кількість проданих товарів) ===")
print(pivot_table)