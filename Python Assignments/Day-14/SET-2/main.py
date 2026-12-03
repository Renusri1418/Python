
from collections import deque
from functools import total_ordering
from typing import TypeVar, Generic


# 1. Product Class
@total_ordering
class Product:

    def __init__(
        self,
        sku: str,
        name: str,
        category: str,
        quantity: int,
        price: float
    ) -> None:

        self.sku = sku
        self.name = name
        self.category = category
        self.quantity = quantity
        self.price = price

    def __eq__(self, other: object) -> bool:

        if not isinstance(other, Product):
            return NotImplemented

        return self.sku == other.sku

    def __lt__(self, other: object) -> bool:

        if not isinstance(other, Product):
            return NotImplemented

        return self.name < other.name

    def __repr__(self) -> str:

        return (
            f"Product({self.sku!r}, {self.name!r}, "
            f"{self.category!r}, {self.quantity}, {self.price})"
        )


# 2. Supplier Class
class Supplier:

    def __init__(self, supplier_id: str, name: str) -> None:

        self.supplier_id = supplier_id
        self.name = name

    def __repr__(self) -> str:

        return f"Supplier({self.supplier_id!r}, {self.name!r})"


# 3. Generic Repository
T = TypeVar("T")


class Repository(Generic[T]):

    def __init__(self) -> None:
        self.records: dict[str, T] = {}

    def add(self, key: str, item: T) -> None:
        self.records[key] = item

    def get(self, key: str) -> T | None:
        return self.records.get(key)

    def remove(self, key: str) -> None:
        self.records.pop(key, None)

    def get_all(self) -> list[T]:
        return list(self.records.values())


# 4. Inventory Manager
class InventoryManager:

    def __init__(self) -> None:

        self.inventory: dict[str, Product] = {}

        self.activity_log: deque[str] = deque(maxlen=10)

    def add_product(self, product: Product) -> None:

        if product.sku in self.inventory:
            print(f"Product already exists: {product.sku}")
            return

        self.inventory[product.sku] = product

        self.activity_log.append(
            f"Added {product.name}: {product.quantity} units"
        )

    def update_stock(self, sku: str, quantity: int) -> None:

        if sku not in self.inventory:
            print(f"Product not found: {sku}")
            return

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        product = self.inventory[sku]

        product.quantity = quantity

        self.activity_log.append(
            f"Updated {product.name}: {quantity} units"
        )

    def remove_product(self, sku: str) -> None:

        product = self.inventory.pop(sku, None)

        if product is not None:

            self.activity_log.append(
                f"Removed {product.name}"
            )

        else:
            print(f"Product not found: {sku}")

    def low_stock(self, threshold: int = 10) -> list[Product]:

        return [
            product
            for product in self.inventory.values()
            if product.quantity < threshold
        ]

    def sort_products(self) -> list[Product]:

        return sorted(
            self.inventory.values(),
            key=lambda p: (
                p.category,
                -p.quantity,
                p.name
            )
        )

    def display_inventory(self) -> None:

        print(f"\n{'RETAIL INVENTORY REPORT':^75}")
        print("-" * 75)

        print(
            f"{'SKU':<12}"
            f"{'Product':<20}"
            f"{'Category':<15}"
            f"{'Quantity':>10}"
            f"{'Price':>15}"
        )

        print("-" * 75)

        for product in self.sort_products():

            print(
                f"{product.sku:<12}"
                f"{product.name:<20}"
                f"{product.category:<15}"
                f"{product.quantity:>10}"
                f"Rs. {product.price:>11,.2f}"
            )


# 5. Integer Caching Demonstration
def demonstrate_integer_caching() -> None:

    a: int = 100
    b: int = 100

    x: int = 1000
    y: int = 1000

    print(f"\n{'INTEGER CACHING DEMONSTRATION':^55}")

    print(f"a == b: {a == b}")
    print(f"a is b: {a is b}")

    print(f"x == y: {x == y}")
    print(f"x is y: {x is y}")

    print("\n== compares values.")
    print("is compares object identity.")


# 6. Main Program
def main() -> None:

    manager = InventoryManager()

    products = [

        Product("P101", "Laptop", "Electronics", 15, 55000),
        Product("P102", "Mouse", "Electronics", 8, 500),
        Product("P103", "Keyboard", "Electronics", 20, 1200),
        Product("P104", "Chair", "Furniture", 5, 3500),
        Product("P105", "Table", "Furniture", 12, 6000),
        Product("P106", "Notebook", "Stationery", 30, 80),
        Product("P107", "Pen", "Stationery", 7, 20)
    ]

    # Add products
    for product in products:
        manager.add_product(product)

    # Display inventory
    manager.display_inventory()

    # Update stock
    manager.update_stock("P102", 18)

    # Remove product
    manager.remove_product("P107")

    # Low stock report
    print(f"\n{'LOW STOCK PRODUCTS':^55}")

    for product in manager.low_stock():

        print(
            f"{product.name:<20}"
            f"Stock: {product.quantity}"
        )

    # Activity log
    print(f"\n{'RECENT STOCK ACTIVITIES':^55}")

    for activity in manager.activity_log:
        print(activity)

    # Generic repository for Product
    product_repository: Repository[Product] = Repository()

    for product in manager.inventory.values():
        product_repository.add(product.sku, product)

    print(
        f"\nProducts in Repository: "
        f"{len(product_repository.get_all())}"
    )

    # Generic repository for Supplier
    supplier_repository: Repository[Supplier] = Repository()

    supplier_repository.add(
        "S101", Supplier("S101", "ABC Suppliers")
    )

    supplier_repository.add(
        "S102", Supplier("S102", "Global Traders")
    )

    print(
        f"Suppliers in Repository: "
        f"{len(supplier_repository.get_all())}"
    )

    print("\nSupplier Details:")

    for supplier in supplier_repository.get_all():
        print(supplier)

    # total_ordering demonstration
    product1 = Product("P201", "Apple", "Food", 10, 100)
    product2 = Product("P202", "Banana", "Food", 20, 50)

    print(f"\nApple < Banana: {product1 < product2}")
    print(f"Apple > Banana: {product1 > product2}")

    # Integer caching
    demonstrate_integer_caching()


if __name__ == "__main__":
    main()
