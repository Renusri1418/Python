
from abc import ABC, abstractmethod
from enum import Enum


# 1. Vehicle Type Enum
class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


# 2. Abstract Vehicle Class
class Vehicle(ABC):

    def __init__(
        self,
        registration_number: str,
        mileage: float,
        vehicle_type: VehicleType
    ) -> None:

        self.registration_number = registration_number
        self.mileage = mileage
        self.vehicle_type = vehicle_type

    @property
    def registration_number(self) -> str:
        return self.__registration_number

    @registration_number.setter
    def registration_number(self, value: str) -> None:

        if not value.strip():
            raise ValueError("Registration number cannot be empty")

        self.__registration_number = value

    @property
    def mileage(self) -> float:
        return self.__mileage

    @mileage.setter
    def mileage(self, value: float) -> None:

        if value < 0:
            raise ValueError("Mileage cannot be negative")

        self.__mileage = value

    @abstractmethod
    def daily_rate(self) -> float:
        pass

    @abstractmethod
    def late_fee(self, days: int) -> float:
        pass


# 3. Car Class
class Car(Vehicle):

    def __init__(self, registration_number: str, mileage: float) -> None:
        super().__init__(
            registration_number, mileage, VehicleType.CAR
        )

    def daily_rate(self) -> float:
        return 1500.0

    def late_fee(self, days: int) -> float:
        return days * 500.0


# 4. Bike Class
class Bike(Vehicle):

    def __init__(self, registration_number: str, mileage: float) -> None:
        super().__init__(
            registration_number, mileage, VehicleType.BIKE
        )

    def daily_rate(self) -> float:
        return 500.0

    def late_fee(self, days: int) -> float:
        return days * 150.0


# 5. Van Class
class Van(Vehicle):

    def __init__(self, registration_number: str, mileage: float) -> None:
        super().__init__(
            registration_number, mileage, VehicleType.VAN
        )

    def daily_rate(self) -> float:
        return 2500.0

    def late_fee(self, days: int) -> float:
        return days * 800.0


# 6. Customer Class
class Customer:

    def __init__(self, customer_id: str, name: str) -> None:
        self.customer_id = customer_id
        self.name = name


# 7. Rental Class - Composition
class Rental:

    def __init__(
        self,
        rental_id: str,
        vehicle: Vehicle,
        customer: Customer,
        days: int,
        late_days: int
    ) -> None:

        if days <= 0 or late_days < 0:
            raise ValueError("Invalid rental duration")

        self.rental_id = rental_id
        self.vehicle = vehicle
        self.customer = customer
        self.days = days
        self.late_days = late_days


# 8. Billing Service
class BillingService:

    def calculate_amount(self, rental: Rental) -> float:

        rental_charge: float = (
            rental.vehicle.daily_rate() * rental.days
        )

        late_charge: float = (
            rental.vehicle.late_fee(rental.late_days)
        )

        return rental_charge + late_charge


# 9. Rental Report Class
class RentalReport:

    def display_report(
        self,
        rentals: list[Rental],
        billing: BillingService
    ) -> None:

        total_revenue: float = 0.0

        print(f"\n{'VEHICLE RENTAL REPORT':^85}")
        print(f"{'=' * 85}")

        print(
            f"{'Rental ID':<12}"
            f"{'Customer':<15}"
            f"{'Vehicle':<12}"
            f"{'Registration':<16}"
            f"{'Days':<8}"
            f"{'Amount':>12}"
        )

        print(f"{'-' * 85}")

        for rental in rentals:

            amount: float = billing.calculate_amount(rental)

            total_revenue += amount

            print(
                f"{rental.rental_id:<12}"
                f"{rental.customer.name:<15}"
                f"{rental.vehicle.vehicle_type.value:<12}"
                f"{rental.vehicle.registration_number:<16}"
                f"{rental.days:<8}"
                f"Rs. {amount:>8,.2f}"
            )

        print(f"{'-' * 85}")
        print(f"Total Rentals: {len(rentals)}")
        print(f"Total Revenue: Rs. {total_revenue:,.2f}")


# 10. Main Driver Program
def main() -> None:

    customers: list[Customer] = [
        Customer("C101", "Asha"),
        Customer("C102", "Bala"),
        Customer("C103", "Charan"),
        Customer("C104", "Divya")
    ]

    vehicles: list[Vehicle] = [
        Car("TN01AB1234", 15000),
        Bike("TN02CD5678", 8000),
        Van("TN03EF9012", 25000),
        Car("TN04GH3456", 12000)
    ]

    rentals: list[Rental] = [

        Rental("R001", vehicles[0], customers[0], 3, 1),
        Rental("R002", vehicles[1], customers[1], 5, 0),
        Rental("R003", vehicles[2], customers[2], 2, 1),
        Rental("R004", vehicles[3], customers[3], 4, 2)
    ]

    billing = BillingService()
    report = RentalReport()

    report.display_report(rentals, billing)


if __name__ == "__main__":
    main()
