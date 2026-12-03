from collections import Counter, defaultdict
from itertools import groupby
from statistics import mean


# Custom exception
class DataQualityError(Exception):
    pass


# Sample sales data
sales = [
    {
        "order_id": 1, "customer": "Asha",
        "category": "Electronics", "product": "Mouse",
        "price": 500, "quantity": 2,
        "date": "2026-01-10", "region": "South", "city": "Chennai"
    },
    {
        "order_id": 2, "customer": "Bala",
        "category": "Furniture", "product": "Chair",
        "price": 2500, "quantity": 1,
        "date": "2026-01-15", "region": "South", "city": "Bengaluru"
    },
    {
        "order_id": 3, "customer": "Asha",
        "category": "Electronics", "product": "Keyboard",
        "price": 1000, "quantity": 1,
        "date": "2026-02-05", "region": "South", "city": "Chennai"
    },
    {
        "order_id": 4, "customer": "Divya",
        "category": "Furniture", "product": "Table",
        "price": 5000, "quantity": 1,
        "date": "2026-02-12", "region": "West", "city": "Mumbai"
    },
    {
        "order_id": 5, "customer": "Charan",
        "category": "Electronics", "product": "Monitor",
        "price": 8000, "quantity": 1,
        "date": "2026-03-01", "region": "West", "city": "Pune"
    },
    {
        "order_id": 6, "customer": "Bala",
        "category": "Electronics", "product": "Mouse",
        "price": 500, "quantity": 3,
        "date": "2026-03-10", "region": "South", "city": "Bengaluru"
    },
    {
        "order_id": 7, "customer": "Esha",
        "category": "Stationery", "product": "Notebook",
        "price": 100, "quantity": 10,
        "date": "2026-03-15", "region": "North", "city": "Delhi"
    },
    {
        "order_id": 8, "customer": "Divya",
        "category": "Furniture", "product": "Desk",
        "price": 4000, "quantity": 1,
        "date": "2026-03-20", "region": "West", "city": "Mumbai"
    },
    {
        "order_id": 9, "customer": "Asha",
        "category": "Stationery", "product": "Pen",
        "price": 50, "quantity": 20,
        "date": "2026-04-02", "region": "South", "city": "Chennai"
    },
    {
        "order_id": 10, "customer": "Farah",
        "category": "Electronics", "product": "Speaker",
        "price": None, "quantity": 1,
        "date": "2026-04-10", "region": "North", "city": "Delhi"
    }
]


# Validate records and continue after bad records
valid_sales = []
data_quality_errors = []

for record in sales:
    try:
        if record["price"] is None:
            raise DataQualityError(
                f"Order {record['order_id']} has a missing price"
            )

        if record["price"] < 0 or record["quantity"] <= 0:
            raise DataQualityError(
                f"Order {record['order_id']} has invalid price or quantity"
            )

        valid_sales.append(record)

    except DataQualityError as error:
        data_quality_errors.append(str(error))
        print("Data quality issue:", error)


# Calculate order value
def order_value(record):
    return record["price"] * record["quantity"]


# Aggregate individual line items into order totals
order_totals = defaultdict(float)

for record in valid_sales:
    order_totals[record["order_id"]] += order_value(record)


# 1. Revenue per category
def revenue_per_category(records):
    revenue = defaultdict(float)

    for record in records:
        revenue[record["category"]] += order_value(record)

    return dict(revenue)


# 2. Top N customers by revenue
def top_customers(records, n=3):
    customer_revenue = defaultdict(float)

    for record in records:
        customer_revenue[record["customer"]] += order_value(record)

    return sorted(
        customer_revenue.items(),
        key=lambda item: item[1],
        reverse=True
    )[:n]


# 3. Partition orders into high and low value
def partition_orders(order_data, threshold=2000):
    high_value = {
        order_id: amount
        for order_id, amount in order_data.items()
        if amount >= threshold
    }

    low_value = {
        order_id: amount
        for order_id, amount in order_data.items()
        if amount < threshold
    }

    return high_value, low_value


# 4. Month-wise sales
def month_wise_sales(records):
    monthly_revenue = defaultdict(float)

    for record in records:
        month = record["date"][:7]
        monthly_revenue[month] += order_value(record)

    return dict(sorted(monthly_revenue.items()))


# 5. Repeat customers
def repeat_customers(records):
    customer_orders = Counter(
        record["customer"] for record in records
    )

    return {
        customer: count
        for customer, count in customer_orders.items()
        if count > 1
    }


# 6. Average basket value (average order total)
def average_basket(order_data):
    return mean(order_data.values())


# Run all six analytics functions
print("\n1. REVENUE PER CATEGORY")
category_revenue = revenue_per_category(valid_sales)
print(category_revenue)

print("\n2. TOP 3 CUSTOMERS")
top_three = top_customers(valid_sales, 3)
print(top_three)

print("\n3. HIGH AND LOW VALUE ORDERS")
high_orders, low_orders = partition_orders(order_totals)
print("High value:", dict(high_orders))
print("Low value:", dict(low_orders))

print("\n4. MONTH-WISE SALES")
monthly_sales = month_wise_sales(valid_sales)
print(monthly_sales)

print("\n5. REPEAT CUSTOMERS")
repeat = repeat_customers(valid_sales)
print(repeat)

print("\n6. AVERAGE BASKET VALUE")
average_value = average_basket(order_totals)
print(f"Rs. {average_value:.2f}")


# Use statistics.mean() to calculate average line-item value
line_item_values = [
    order_value(record) for record in valid_sales
]

print("\nAVERAGE LINE-ITEM VALUE")
print(f"Rs. {mean(line_item_values):.2f}")


# Multi-level grouping: region -> city -> order count
region_city_orders = defaultdict(lambda: defaultdict(set))

for record in valid_sales:
    region_city_orders[record["region"]][record["city"]].add(
        record["order_id"]
    )

region_city_counts = {
    region: {
        city: len(order_ids)
        for city, order_ids in cities.items()
    }
    for region, cities in region_city_orders.items()
}

print("\nREGION -> CITY -> ORDER COUNT")
print(region_city_counts)


# Demonstrate itertools.groupby() on sorted records
print("\nORDERS GROUPED BY REGION")

sorted_sales = sorted(valid_sales, key=lambda x: x["region"])

for region, group in groupby(
    sorted_sales,
    key=lambda x: x["region"]
):
    group_records = list(group)
    print(region, ":", len({
        record["order_id"] for record in group_records
    }), "orders")


# Python results for comparison with SQL Server
print("\nPYTHON RECONCILIATION SUMMARY")
print("Valid order IDs:", sorted(order_totals.keys()))
print("Valid line items:", len(valid_sales))
print("Rejected records:", len(data_quality_errors))
print("Total revenue:", sum(order_totals.values()))


# Unit checks for the sample dataset
# Unit checks for the sample dataset
assert category_revenue == {
    "Electronics": 11500,
    "Furniture": 11500,
    "Stationery": 2000
}

assert dict(repeat) == {
    "Asha": 3,
    "Bala": 2,
    "Divya": 2
}

assert len(data_quality_errors) == 1
assert sum(order_totals.values()) == 25000

assert round(average_value, 2) == 2777.78

print("\nAll data checks passed.")