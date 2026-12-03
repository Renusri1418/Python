from functools import reduce

# Callable class for applying discounts
class DiscountRule:
    def __init__(self, name, percentage):
        self.name = name
        self.percentage = percentage

    def __call__(self, amount):
        discount = amount * self.percentage / 100
        final_amount = amount - discount

        print(
            f"{self.name}: {self.percentage}% discount "
            f"= Rs. {discount:.2f}"
        )

        return final_amount


# Configure three discount types
early_bird = DiscountRule("Early-bird", 10)
sibling = DiscountRule("Sibling", 5)
scholarship = DiscountRule("Scholarship", 15)

discount_rules = [early_bird, sibling, scholarship]

# Apply discounts one after another using reduce()
initial_fee = 20000

print("DISCOUNT APPLICATION")
final_fee = reduce(
    lambda amount, rule: rule(amount),
    discount_rules,
    initial_fee
)

print(f"Initial fee: Rs. {initial_fee:.2f}")
print(f"Final fee: Rs. {final_fee:.2f}")


# Original procedural function
def calculate_fees_procedural(students):
    result = []

    for student in students:
        if student["active"]:
            fee = student["fee"]

            if student["sibling"]:
                fee = fee - (fee * 0.05)

            if student["scholarship"]:
                fee = fee - (fee * 0.10)

            result.append({
                "name": student["name"],
                "final_fee": round(fee, 2)
            })

    return result


# Refactored version using comprehensions and a lambda
def calculate_fees_functional(students):
    active_students = filter(
        lambda student: student["active"],
        students
    )

    return [
        {
            "name": student["name"],
            "final_fee": round(
                student["fee"]
                * (0.95 if student["sibling"] else 1)
                * (0.90 if student["scholarship"] else 1),
                2
            )
        }
        for student in active_students
    ]


students = [
    {
        "name": "Anu",
        "fee": 20000,
        "active": True,
        "sibling": True,
        "scholarship": False
    },
    {
        "name": "Bala",
        "fee": 25000,
        "active": True,
        "sibling": False,
        "scholarship": True
    },
    {
        "name": "Charan",
        "fee": 18000,
        "active": False,
        "sibling": True,
        "scholarship": True
    },
    {
        "name": "Divya",
        "fee": 30000,
        "active": True,
        "sibling": True,
        "scholarship": True
    }
]

original_result = calculate_fees_procedural(students)
refactored_result = calculate_fees_functional(students)

print("\nPROCEDURAL RESULT")
print(original_result)

print("\nFUNCTIONAL RESULT")
print(refactored_result)

# Unit-test style assertion: both versions must match
assert original_result == refactored_result
print("Both implementations produce the same result.")


# Bound methods as callables
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_name(self):
        return self.name

    def get_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        return "F"


student_list = [
    Student("Kiran", 82),
    Student("Asha", 95),
    Student("Manoj", 68)
]

# Bound method passed as the sorting key
sorted_students = sorted(
    student_list,
    key=lambda student: student.display_name()
)

print("\nSORTED STUDENTS")
for student in sorted_students:
    print(student.display_name(), student.get_grade())


# Constructor reference passed to map()
class FeeRecord:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"FeeRecord({self.name})"


student_names = ["Asha", "Kiran", "Manoj"]
fee_records = list(map(FeeRecord, student_names))

print("\nCONSTRUCTOR REFERENCES")
print(fee_records)


# Dictionary dispatch table
def apply_early_bird(amount):
    return early_bird(amount)


def apply_sibling(amount):
    return sibling(amount)


def apply_scholarship(amount):
    return scholarship(amount)


discount_dispatch = {
    "early": apply_early_bird,
    "sibling": apply_sibling,
    "scholarship": apply_scholarship
}

print("\nDISPATCH TABLE")
amount = 10000
amount = discount_dispatch["early"](amount)
print(f"Amount after early-bird discount: Rs. {amount:.2f}")


# Closure late-binding problem
print("\nCLOSURE LATE-BINDING PROBLEM")

rates = [5, 10, 15]

# Incorrect: every lambda refers to the final value of rate
wrong_functions = [
    lambda amount: amount * rate / 100
    for rate in rates
]

print("Incorrect results:")
print([function(1000) for function in wrong_functions])

# Correct: capture rate using a default argument
correct_functions = [
    lambda amount, rate=rate: amount * rate / 100
    for rate in rates
]

print("Correct results:")
print([function(1000) for function in correct_functions])

# Assertions to verify correct discount calculations
assert early_bird(1000) == 900
assert round(sibling(1000), 2) == 950
assert round(scholarship(1000), 2) == 850
assert [function(1000) for function in correct_functions] == [
    50, 100, 150
]

print("\nAll assertions passed.")