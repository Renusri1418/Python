
from dataclasses import dataclass
from functools import total_ordering
from datetime import datetime
import heapq


# 1. Learner Class
@dataclass
class Learner:
    learner_id: str
    name: str
    course: str
    seniority: int
    score: float
    registered_at: str
    completed_courses: frozenset[str]


# 2. Waitlist Manager
class WaitlistManager:

    def __init__(self) -> None:

        self.waitlist: list[tuple[int, str, str, Learner]] = []
        self.registrations: set[tuple[str, str]] = set()
        self.duplicate_count: int = 0

    def add_learner(self, learner: Learner) -> None:

        key = (
            learner.learner_id,
            learner.course
        )

        # Remove duplicate registrations
        if key in self.registrations:

            self.duplicate_count += 1

            print(
                f"Duplicate registration rejected: "
                f"{learner.name}"
            )

            return

        self.registrations.add(key)

        # Higher seniority first, then earlier registration
        heapq.heappush(
            self.waitlist,
            (
                -learner.seniority,
                learner.registered_at,
                learner.learner_id,
                learner
            )
        )

    def promote_learners(self) -> list[Learner]:

        promoted: list[Learner] = []

        while self.waitlist:

            priority, registered, learner_id, learner = (
                heapq.heappop(self.waitlist)
            )

            promoted.append(learner)

        return promoted


# 3. Total Ordering for Comparator-Style Sorting
@total_ordering
class RankedLearner:

    def __init__(
        self,
        course: str,
        score: float,
        name: str
    ) -> None:

        self.course = course
        self.score = score
        self.name = name

    def __eq__(self, other: object) -> bool:

        if not isinstance(other, RankedLearner):
            return NotImplemented

        return (
            self.course,
            self.score,
            self.name
        ) == (
            other.course,
            other.score,
            other.name
        )

    def __lt__(self, other: object) -> bool:

        if not isinstance(other, RankedLearner):
            return NotImplemented

        return (
            self.course,
            -self.score,
            self.name
        ) < (
            other.course,
            -other.score,
            other.name
        )

    def __repr__(self) -> str:

        return (
            f"{self.course} - {self.name} "
            f"({self.score})"
        )


# 4. Generator-Based Batch Iterator
def learner_batches(
    learners: list[Learner],
    batch_size: int
):

    for i in range(0, len(learners), batch_size):

        yield learners[i:i + batch_size]


# 5. Check Prerequisites
def check_eligibility(learner: Learner) -> bool:

    mandatory_courses: frozenset[str] = frozenset(
        {"Python Basics", "SQL Basics"}
    )

    completed: frozenset[str] = learner.completed_courses

    missing: set[str] = mandatory_courses - completed

    if not missing:
        return True

    print(
        f"{learner.name} is not eligible. "
        f"Missing: {', '.join(sorted(missing))}"
    )

    return False


# 6. Main Program
def main() -> None:

    waitlist = WaitlistManager()

    learners: list[Learner] = [

        Learner(
            "L101", "Asha", "Python", 5, 95,
            "2026-12-01 09:00",
            frozenset({"Python Basics", "SQL Basics"})
        ),

        Learner(
            "L102", "Bala", "Python", 3, 88,
            "2026-12-01 09:30",
            frozenset({"Python Basics", "SQL Basics"})
        ),

        Learner(
            "L103", "Charan", "SQL", 7, 92,
            "2026-12-01 10:00",
            frozenset({"Python Basics", "SQL Basics"})
        ),

        Learner(
            "L104", "Divya", "Python", 5, 91,
            "2026-12-01 08:30",
            frozenset({"Python Basics"})
        ),

        Learner(
            "L105", "Eshan", "SQL", 2, 85,
            "2026-12-01 11:00",
            frozenset({"Python Basics", "SQL Basics"})
        ),

        Learner(
            "L106", "Farah", "Python", 4, 89,
            "2026-12-01 09:15",
            frozenset({"Python Basics", "SQL Basics"})
        )
    ]

    # Add learners to waitlist
    print(f"\n{'WAITLIST REGISTRATION':^60}")
    print("-" * 60)

    for learner in learners:
        waitlist.add_learner(learner)

    # Attempt duplicate registration
    duplicate = Learner(
        "L101", "Asha", "Python", 5, 95,
        "2026-12-01 12:00",
        frozenset({"Python Basics", "SQL Basics"})
    )

    waitlist.add_learner(duplicate)

    print(f"\nTotal Valid Registrations: {len(waitlist.registrations)}")
    print(f"Duplicates Removed: {waitlist.duplicate_count}")

    # Promote learners
    promoted = waitlist.promote_learners()

    print(f"\n{'PROMOTED LEARNERS':^60}")
    print("-" * 60)

    for learner in promoted:

        print(
            f"{learner.name:<12}"
            f"Seniority: {learner.seniority:<5}"
            f"Registered: {learner.registered_at}"
        )

    # Sort final roster using key function
    final_roster = sorted(
        promoted,
        key=lambda learner: (
            learner.course,
            -learner.score,
            learner.name
        )
    )

    print(f"\n{'FINAL COURSE ROSTER - KEY SORTING':^65}")
    print("-" * 65)

    for learner in final_roster:

        print(
            f"{learner.course:<12}"
            f"{learner.name:<12}"
            f"Score: {learner.score}"
        )

    # Comparator-style approach using total_ordering
    ranked_learners = [
        RankedLearner(
            learner.course,
            learner.score,
            learner.name
        )
        for learner in promoted
    ]

    ranked_learners.sort()

    print(f"\n{'COMPARATOR-STYLE SORTING':^60}")
    print("-" * 60)

    for learner in ranked_learners:
        print(learner)

    # Generator-based batches
    print(f"\n{'GENERATOR-BASED BATCHES':^60}")
    print("-" * 60)

    for batch_number, batch in enumerate(
        learner_batches(final_roster, 2),
        start=1
    ):

        print(f"Batch {batch_number}:")

        for learner in batch:
            print(f"  {learner.name} - {learner.course}")

    # Prerequisite eligibility
    print(f"\n{'PREREQUISITE ELIGIBILITY':^60}")
    print("-" * 60)

    for learner in learners:
        result = check_eligibility(learner)

        if result:
            print(f"{learner.name}: Eligible")
        else:
            print(f"{learner.name}: Not Eligible")


if __name__ == "__main__":
    main()
