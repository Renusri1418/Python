
from dataclasses import dataclass
from datetime import date


# 1. Learner Class
class Learner:

    def __init__(self, learner_id: str, name: str) -> None:

        self.learner_id = learner_id
        self.name = name

    def __eq__(self, other: object) -> bool:

        if not isinstance(other, Learner):
            return NotImplemented

        return self.learner_id == other.learner_id

    def __hash__(self) -> int:
        return hash(self.learner_id)

    @staticmethod
    def validate_learner_id(learner_id: str) -> bool:

        return (
            len(learner_id) == 4
            and learner_id.startswith("L")
            and learner_id[1:].isdigit()
        )

    @classmethod
    def from_dictionary(cls, data: dict[str, str]) -> "Learner":

        return cls(
            data["learner_id"],
            data["name"]
        )


# 2. Course Class
class Course:

    def __init__(self, course_id: str, course_name: str) -> None:

        self.course_id = course_id
        self.course_name = course_name

    def __eq__(self, other: object) -> bool:

        if not isinstance(other, Course):
            return NotImplemented

        return self.course_id == other.course_id

    def __hash__(self) -> int:
        return hash(self.course_id)


# 3. Immutable Attendance Record
@dataclass(frozen=True)
class AttendanceRecord:

    learner_id: str
    learner_name: str
    attendance_date: date
    status: str


# 4. Parse Attendance Lines
def parse_attendance(line: str) -> AttendanceRecord:

    parts: list[str] = line.strip().split("|")

    if len(parts) != 4:
        raise ValueError("Incorrect number of fields")

    learner_id, name, date_text, status = parts

    if not Learner.validate_learner_id(learner_id):
        raise ValueError("Invalid learner ID")

    if not name.strip():
        raise ValueError("Learner name cannot be empty")

    if status not in ("P", "A"):
        raise ValueError("Invalid attendance status")

    try:
        attendance_date: date = date.fromisoformat(date_text)
    except ValueError:
        raise ValueError("Invalid date format")

    return AttendanceRecord(
        learner_id,
        name.strip(),
        attendance_date,
        status
    )


# 5. Generate Attendance Report
def generate_report(records: list[AttendanceRecord]) -> None:

    print(f"\n{'ATTENDANCE REPORT':^75}")
    print(f"{'=' * 75}")

    header: str = (
        "Learner ID".ljust(15)
        + "Learner Name".ljust(20)
        + "Date".ljust(18)
        + "Status".rjust(10)
    )

    print(header)
    print("-" * 75)

    for record in records:

        print(
            record.learner_id.ljust(15)
            + record.learner_name.ljust(20)
            + str(record.attendance_date).ljust(18)
            + record.status.rjust(10)
        )

    print("-" * 75)

    total: int = len(records)

    present: int = sum(
        1 for record in records if record.status == "P"
    )

    absent: int = total - present

    percentage: float = (
        present / total * 100 if total > 0 else 0.0
    )

    print(f"Total Records : {total}")
    print(f"Present       : {present}")
    print(f"Absent        : {absent}")
    print(f"Attendance %  : {percentage:.2f}%")


# 6. Demonstrate Dictionary Keys
def demonstrate_dictionary_keys() -> None:

    learner1 = Learner("L101", "Asha")
    learner2 = Learner("L102", "Bala")
    learner3 = Learner("L101", "Asha Sharma")

    learner_attendance: dict[Learner, int] = {

        learner1: 90,
        learner2: 85
    }

    print(f"\n{'LEARNER DICTIONARY':^60}")

    print(f"Original Dictionary Size: {len(learner_attendance)}")

    learner_attendance[learner3] = 95

    print(f"After Adding Duplicate ID: {len(learner_attendance)}")

    for learner, percentage in learner_attendance.items():

        print(
            f"{learner.learner_id} - "
            f"{learner.name}: {percentage}%"
        )

    # Course dictionary
    course1 = Course("C101", "Python")
    course2 = Course("C102", "SQL")
    course3 = Course("C101", "Python Programming")

    course_marks: dict[Course, int] = {

        course1: 90,
        course2: 85
    }

    course_marks[course3] = 95

    print(f"\nCourse Dictionary Size: {len(course_marks)}")


# 7. Main Driver Program
def main() -> None:

    attendance_lines: list[str] = [

        "L101|Asha|2026-12-01|P",
        "L102|Bala|2026-12-01|A",
        "L103|Charan|2026-12-01|P",
        "L104|Divya|2026-12-01|P",
        "L105|Eshan|2026-12-01|A",
        "INVALID|Farah|2026-12-01|P",
        "L106|Gokul|invalid-date|P",
        "L107|Hema|2026-12-01|X",
        "L108|Ishan|2026-12-01"
    ]

    valid_records: list[AttendanceRecord] = []

    print(f"\n{'ATTENDANCE DATA VALIDATION':^65}")
    print(f"{'=' * 65}")

    for line in attendance_lines:

        try:
            record: AttendanceRecord = parse_attendance(line)

            valid_records.append(record)

            print(f"Valid Record: {record.learner_id}")

        except ValueError as error:

            print(f"Malformed Record: {line}")
            print(f"Reason: {error}")

    # Generate report
    generate_report(valid_records)

    # Demonstrate immutable dataclass
    print(f"\n{'IMMUTABLE ATTENDANCE RECORD':^65}")

    if valid_records:

        record = valid_records[0]

        print(record)

        try:
            record.status = "A"

        except AttributeError as error:

            print(f"Modification Error: {error}")

    # Static method demonstration
    print(f"\n{'STATIC METHOD DEMONSTRATION':^65}")

    print(
        f"Valid ID: "
        f"{Learner.validate_learner_id('L101')}"
    )

    print(
        f"Invalid ID: "
        f"{Learner.validate_learner_id('ABC1')}"
    )

    # Class method demonstration
    print(f"\n{'CLASS METHOD DEMONSTRATION':^65}")

    learner_data: dict[str, str] = {

        "learner_id": "L109",
        "name": "Jaya"
    }

    new_learner = Learner.from_dictionary(learner_data)

    print(
        f"Created Learner: "
        f"{new_learner.learner_id} - {new_learner.name}"
    )

    # Dictionary key demonstration
    demonstrate_dictionary_keys()


if __name__ == "__main__":
    main()
