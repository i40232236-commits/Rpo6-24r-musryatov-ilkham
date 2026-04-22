import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# 1. Подключение к PostgreSQL
# ЗАМЕНИ пароль 1234 на свой реальный пароль PostgreSQL
db_url = "postgresql+psycopg2://postgres:Fonfax@localhost:5432/shop_analytics"

engine = create_engine(db_url)

# 2. Выгрузка данных из базы
query = """
SELECT sale_date, total_amount
FROM sales
ORDER BY sale_date ASC;
"""

df = pd.read_sql(query, engine)

# 3. Подготовка данных
df["sale_date"] = pd.to_datetime(df["sale_date"])
df.set_index("sale_date", inplace=True)

# 4. Динамика 1: дневная выручка
daily_sales = df["total_amount"].resample("D").sum().fillna(0)

print("--- 1. Дневная выручка (последние 5 дней) ---")
print(daily_sales.tail(5))
print("\n")

# 5. Динамика 2: накопительная выручка
cumulative_sales = daily_sales.cumsum()

print("--- 2. Накопительная выручка (последние 5 дней) ---")
print(cumulative_sales.tail(5))
print("\n")

# 6. Динамика 3: скользящее среднее за 7 дней
rolling_avg_7d = daily_sales.rolling(window=7).mean().fillna(0)

print("--- 3. Скользящее среднее за 7 дней (последние 5 дней) ---")
print(rolling_avg_7d.tail(5))
print("\n")

# 7. Сборка в единую таблицу
analytics_df = pd.DataFrame({
    "Дневная выручка": daily_sales,
    "Накопительный итог": cumulative_sales,
    "Тренд (7 дней)": rolling_avg_7d
}).round(2)

print("--- ИТОГОВАЯ ТАБЛИЦА ДИНАМИКИ (последние 10 строк) ---")
print(analytics_df.tail(10))

# 8. Построение графиков
fig, axes = plt.subplots(2, 1, figsize=(14, 10))

# Верхний график: столбцы + линия тренда
axes[0].bar(daily_sales.index, daily_sales.values, label="Дневная выручка")
axes[0].plot(rolling_avg_7d.index, rolling_avg_7d.values, label="Тренд (7 дней)")
axes[0].set_title("Динамика продаж и скользящее среднее (Тренд)")
axes[0].set_xlabel("Дата")
axes[0].set_ylabel("Сумма")
axes[0].legend()
axes[0].grid(True)

# Нижний график: накопительный итог + заливка
axes[1].plot(cumulative_sales.index, cumulative_sales.values, label="Накопительный итог")
axes[1].fill_between(cumulative_sales.index, cumulative_sales.values, alpha=0.3)
axes[1].set_title("Накопительная выручка за весь период")
axes[1].set_xlabel("Дата")
axes[1].set_ylabel("Общая сумма")
axes[1].legend()
axes[1].grid(True)

plt.tight_layout()
plt.savefig("dashboard.png")
plt.show()