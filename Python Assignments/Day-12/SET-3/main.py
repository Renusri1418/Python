
from abc import ABC, abstractmethod
from enum import Enum


# 1. Visit Type Enum
class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


# 2. Patient Class
class Patient:

    def __init__(self, patient_id: str, name: str) -> None:
        self.patient_id = patient_id
        self.name = name


# 3. Doctor Class
class Doctor:

    def __init__(self, doctor_id: str, name: str, department: str) -> None:
        self.doctor_id = doctor_id
        self.name = name
        self.department = department


# 4. Abstract Visit Class
class Visit(ABC):

    def __init__(
        self,
        visit_id: str,
        patient: Patient,
        doctor: Doctor,
        visit_type: VisitType
    ) -> None:

        self.visit_id = visit_id
        self.patient = patient
        self.doctor = doctor
        self.visit_type = visit_type

    # Read-only patient identifier
    @property
    def patient_id(self) -> str:
        return self.patient.patient_id

    @abstractmethod
    def calculate_bill(self) -> float:
        pass


# 5. Outpatient Visit
class OutPatientVisit(Visit):

    def __init__(
        self,
        visit_id: str,
        patient: Patient,
        doctor: Doctor,
        consultation_fee: float,
        test_fee: float
    ) -> None:

        super().__init__(
            visit_id, patient, doctor, VisitType.OUTPATIENT
        )

        self.consultation_fee = consultation_fee
        self.test_fee = test_fee

    def calculate_bill(self) -> float:

        return self.consultation_fee + self.test_fee


# 6. Inpatient Visit
class InPatientVisit(Visit):

    def __init__(
        self,
        visit_id: str,
        patient: Patient,
        doctor: Doctor,
        days: int,
        per_day_charge: float,
        treatment_fee: float
    ) -> None:

        super().__init__(
            visit_id, patient, doctor, VisitType.INPATIENT
        )

        self.days = days
        self.per_day_charge = per_day_charge
        self.treatment_fee = treatment_fee

    def calculate_bill(self) -> float:

        return (
            self.days * self.per_day_charge
            + self.treatment_fee
        )


# 7. Emergency Visit
class EmergencyVisit(Visit):

    def __init__(
        self,
        visit_id: str,
        patient: Patient,
        doctor: Doctor,
        base_fee: float,
        surcharge_percentage: float
    ) -> None:

        super().__init__(
            visit_id, patient, doctor, VisitType.EMERGENCY
        )

        self.base_fee = base_fee
        self.surcharge_percentage = surcharge_percentage

    def calculate_bill(self) -> float:

        surcharge: float = (
            self.base_fee * self.surcharge_percentage / 100
        )

        return self.base_fee + surcharge


# 8. Hospital Billing Report
class BillingReport:

    def generate_report(self, visits: list[Visit]) -> None:

        total_bill: float = 0.0

        print(f"\n{'HOSPITAL BILLING REPORT':^85}")
        print(f"{'=' * 85}")

        print(
            f"{'Visit ID':<12}"
            f"{'Patient':<12}"
            f"{'Doctor':<15}"
            f"{'Department':<15}"
            f"{'Visit Type':<15}"
            f"{'Bill':>12}"
        )

        print(f"{'-' * 85}")

        # Runtime polymorphism
        for visit in visits:

            amount: float = visit.calculate_bill()

            total_bill += amount

            print(
                f"{visit.visit_id:<12}"
                f"{visit.patient.name:<12}"
                f"{visit.doctor.name:<15}"
                f"{visit.doctor.department:<15}"
                f"{visit.visit_type.value:<15}"
                f"Rs. {amount:>8,.2f}"
            )

        print(f"{'-' * 85}")
        print(f"Total Visits: {len(visits)}")
        print(f"Total Hospital Revenue: Rs. {total_bill:,.2f}")


# 9. Department-wise Monthly Totals
def department_monthly_totals() -> None:

    departments: list[str] = [
        "Cardiology",
        "Neurology",
        "Orthopedics"
    ]

    months: list[str] = [
        "January",
        "February",
        "March",
        "April"
    ]

    monthly_totals: list[list[float]] = [

        [25000, 30000, 28000, 32000],
        [18000, 20000, 22000, 24000],
        [15000, 17000, 16000, 19000]
    ]

    column_totals: list[float] = [0.0] * 4

    print(f"\n{'DEPARTMENT-WISE MONTHLY TOTALS':^85}")
    print(f"{'=' * 85}")

    print(
        f"{'Department':<18}"
        + "".join(f"{month:>13}" for month in months)
        + f"{'Total':>13}"
    )

    print(f"{'-' * 85}")

    for index, department in enumerate(departments):

        row_total: float = sum(monthly_totals[index])

        for j in range(4):
            column_totals[j] += monthly_totals[index][j]

        print(
            f"{department:<18}"
            + "".join(
                f"{value:>13,.2f}"
                for value in monthly_totals[index]
            )
            + f"{row_total:>13,.2f}"
        )

    print(f"{'-' * 85}")

    print(
        f"{'Total':<18}"
        + "".join(f"{value:>13,.2f}" for value in column_totals)
        + f"{sum(column_totals):>13,.2f}"
    )


# 10. Main Driver Program
def main() -> None:

    patients: list[Patient] = [

        Patient("P101", "Asha"),
        Patient("P102", "Bala"),
        Patient("P103", "Charan"),
        Patient("P104", "Divya")
    ]

    doctors: list[Doctor] = [

        Doctor("D101", "Dr. Ravi", "Cardiology"),
        Doctor("D102", "Dr. Meena", "Neurology"),
        Doctor("D103", "Dr. Arun", "Orthopedics"),
        Doctor("D104", "Dr. Priya", "Cardiology")
    ]

    visits: list[Visit] = [

        OutPatientVisit(
            "V001", patients[0], doctors[0], 500, 300
        ),

        InPatientVisit(
            "V002", patients[1], doctors[1], 3, 2000, 1000
        ),

        EmergencyVisit(
            "V003", patients[2], doctors[2], 1500, 20
        ),

        OutPatientVisit(
            "V004", patients[3], doctors[3], 500, 500
        )
    ]

    report = BillingReport()

    report.generate_report(visits)

    department_monthly_totals()


if __name__ == "__main__":
    main()
