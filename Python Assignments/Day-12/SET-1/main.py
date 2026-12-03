
from abc import ABC, abstractmethod
from enum import Enum


# 1. Policy Status Enum
class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"


# 2. Abstract Base Class
class Policy(ABC):

    def __init__(
        self,
        policy_number: str,
        holder_name: str,
        status: PolicyStatus
    ) -> None:

        self.policy_number = policy_number
        self.holder_name = holder_name
        self.status = status

    # Encapsulation using property
    @property
    def policy_number(self) -> str:
        return self.__policy_number

    @policy_number.setter
    def policy_number(self, value: str) -> None:

        if not value.startswith("POL") or len(value) != 7:
            raise ValueError("Invalid policy number")

        self.__policy_number = value

    # Abstract method
    @abstractmethod
    def calculate_premium(self) -> float:
        pass


# 3. Motor Policy
class MotorPolicy(Policy):

    def __init__(
        self,
        policy_number: str,
        holder_name: str,
        status: PolicyStatus,
        vehicle_value: float
    ) -> None:

        super().__init__(policy_number, holder_name, status)
        self.vehicle_value = vehicle_value

    def calculate_premium(self) -> float:

        return 2000 + (self.vehicle_value * 0.02)


# 4. Health Policy
class HealthPolicy(Policy):

    def __init__(
        self,
        policy_number: str,
        holder_name: str,
        status: PolicyStatus,
        sum_insured: float,
        age: int
    ) -> None:

        super().__init__(policy_number, holder_name, status)
        self.sum_insured = sum_insured
        self.age = age

    def calculate_premium(self) -> float:

        return 3000 + (self.sum_insured * 0.01) + (self.age * 50)


# 5. Travel Policy
class TravelPolicy(Policy):

    def __init__(
        self,
        policy_number: str,
        holder_name: str,
        status: PolicyStatus,
        travel_days: int,
        coverage: float
    ) -> None:

        super().__init__(policy_number, holder_name, status)
        self.travel_days = travel_days
        self.coverage = coverage

    def calculate_premium(self) -> float:

        return 500 + (self.travel_days * 100) + (self.coverage * 0.005)


# 6. Home Policy - New Policy
class HomePolicy(Policy):

    def __init__(
        self,
        policy_number: str,
        holder_name: str,
        status: PolicyStatus,
        property_value: float
    ) -> None:

        super().__init__(policy_number, holder_name, status)
        self.property_value = property_value

    def calculate_premium(self) -> float:

        return 1500 + (self.property_value * 0.005)


# 7. Main Driver Program
def main() -> None:

    policies: list[Policy] = [

        MotorPolicy(
            "POL1001", "Asha", PolicyStatus.ACTIVE, 800000
        ),

        MotorPolicy(
            "POL1002", "Bala", PolicyStatus.ACTIVE, 600000
        ),

        HealthPolicy(
            "POL1003", "Charan", PolicyStatus.ACTIVE, 500000, 30
        ),

        HealthPolicy(
            "POL1004", "Divya", PolicyStatus.DRAFT, 300000, 40
        ),

        TravelPolicy(
            "POL1005", "Eshan", PolicyStatus.ACTIVE, 7, 100000
        ),

        TravelPolicy(
            "POL1006", "Farah", PolicyStatus.LAPSED, 10, 200000
        ),

        HomePolicy(
            "POL1007", "Gokul", PolicyStatus.ACTIVE, 3000000
        ),

        HomePolicy(
            "POL1008", "Hema", PolicyStatus.DRAFT, 2500000
        )
    ]

    # 8. Single Polymorphic Report Loop
    print(f"\n{'INSURANCE POLICY REPORT':^75}")
    print(f"{'=' * 75}")

    print(
        f"{'Policy No.':<15}"
        f"{'Holder':<15}"
        f"{'Policy Type':<18}"
        f"{'Status':<15}"
        f"{'Premium':>12}"
    )

    print(f"{'-' * 75}")

    total_premium: float = 0.0

    for policy in policies:

        premium: float = policy.calculate_premium()

        total_premium += premium

        print(
            f"{policy.policy_number:<15}"
            f"{policy.holder_name:<15}"
            f"{type(policy).__name__:<18}"
            f"{policy.status.value:<15}"
            f"Rs. {premium:>8,.2f}"
        )

    print(f"{'-' * 75}")
    print(f"Total Policies: {len(policies)}")
    print(f"Total Premium: Rs. {total_premium:,.2f}")

    # 9. Two-dimensional monthly collection list
    monthly_collections: list[list[float]] = [

        [12000, 13000, 12500, 14000],
        [10000, 11000, 11500, 12000],
        [9000, 9500, 10000, 10500]
    ]

    regions: list[str] = ["North", "South", "East"]
    months: list[str] = ["January", "February", "March", "April"]

    print(f"\n{'MONTHLY PREMIUM COLLECTION':^75}")
    print(f"{'=' * 75}")

    print(
        f"{'Region':<15}"
        + "".join(f"{month:>13}" for month in months)
        + f"{'Total':>13}"
    )

    print(f"{'-' * 75}")

    # Calculate row totals
    column_totals: list[float] = [0.0] * 4

    for index, region in enumerate(regions):

        row_total: float = sum(monthly_collections[index])

        for j in range(4):
            column_totals[j] += monthly_collections[index][j]

        print(
            f"{region:<15}"
            + "".join(
                f"{value:>13,.2f}"
                for value in monthly_collections[index]
            )
            + f"{row_total:>13,.2f}"
        )

    print(f"{'-' * 75}")

    # Display column totals
    print(
        f"{'Total':<15}"
        + "".join(f"{value:>13,.2f}" for value in column_totals)
        + f"{sum(column_totals):>13,.2f}"
    )


if __name__ == "__main__":
    main()
