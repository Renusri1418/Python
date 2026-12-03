
from dataclasses import dataclass
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import heapq


# 1. Ticket Class
@dataclass
class Ticket:
    ticket_no: str
    user: str
    summary: str
    priority: int
    created_at: str
    category: str
    resolved: bool = False


# 2. Remove Duplicate Tickets
def remove_duplicates(tickets: list[Ticket]) -> list[Ticket]:

    unique: dict[tuple[str, str], Ticket] = {}

    for ticket in tickets:

        key = (ticket.user.lower(), ticket.summary.lower())

        if key not in unique:
            unique[key] = ticket

        elif ticket.created_at < unique[key].created_at:
            unique[key] = ticket

    return list(unique.values())


# 3. Sort Tickets
def sort_tickets(tickets: list[Ticket]) -> list[Ticket]:

    return sorted(
        tickets,
        key=lambda t: (-t.priority, t.created_at, t.ticket_no)
    )


# 4. Priority Queue using heapq
def process_priority_queue(tickets: list[Ticket]) -> None:

    queue: list[tuple[int, str, str, Ticket]] = []

    for ticket in tickets:

        heapq.heappush(
            queue,
            (
                -ticket.priority,
                ticket.created_at,
                ticket.ticket_no,
                ticket
            )
        )

    print(f"\n{'PRIORITY QUEUE':^65}")
    print("-" * 65)

    while queue:

        priority, created, number, ticket = heapq.heappop(queue)

        print(
            f"{ticket.ticket_no} | "
            f"Priority: {ticket.priority} | "
            f"User: {ticket.user}"
        )


# 5. Custom Iterator for Unresolved Tickets
class UnresolvedTicketIterator:

    def __init__(self, tickets: list[Ticket]) -> None:

        self.tickets = tickets
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self) -> Ticket:

        while self.index < len(self.tickets):

            ticket = self.tickets[self.index]
            self.index += 1

            if not ticket.resolved:
                return ticket

        raise StopIteration


# 6. Generate 30 Sample Tickets
def generate_tickets() -> list[Ticket]:

    users = ["Asha", "Bala", "Charan", "Divya", "Eshan"]
    categories = ["Login", "Payment", "Network", "Database"]
    summaries = [
        "Login issue",
        "Payment failure",
        "Network error",
        "Database issue"
    ]

    tickets: list[Ticket] = []

    base_date = datetime(2026, 12, 1, 9, 0)

    for i in range(30):

        user = users[i % len(users)]
        category = categories[i % len(categories)]
        summary = summaries[i % len(summaries)]

        created = base_date + timedelta(minutes=i * 5)

        ticket = Ticket(
            ticket_no=f"T{i + 1:03}",
            user=user,
            summary=summary,
            priority=(i % 5) + 1,
            created_at=created.strftime("%Y-%m-%d %H:%M"),
            category=category,
            resolved=(i % 3 == 0)
        )

        tickets.append(ticket)

    # Add deliberate duplicate records
    tickets.append(
        Ticket(
            "T031", "Asha", "Login issue", 5,
            "2026-12-01 12:00", "Login", False
        )
    )

    return tickets


# 7. Category and User Reports
def generate_statistics(tickets: list[Ticket]) -> None:

    category_count = Counter(
        ticket.category for ticket in tickets
    )

    user_tickets = defaultdict(list)

    for ticket in tickets:
        user_tickets[ticket.user].append(ticket.ticket_no)

    print(f"\n{'TICKETS BY CATEGORY':^50}")

    for category, count in category_count.items():
        print(f"{category:<20}: {count}")

    print(f"\n{'TICKETS BY USER':^50}")

    for user, ticket_numbers in user_tickets.items():

        print(
            f"{user:<15}: "
            f"{len(ticket_numbers)} tickets"
        )


# 8. Main Program
def main() -> None:

    tickets = generate_tickets()

    print(f"\nTotal Tickets Received: {len(tickets)}")

    unique_tickets = remove_duplicates(tickets)

    print(f"Tickets After Duplicate Removal: {len(unique_tickets)}")
    print(
        f"Duplicates Removed: "
        f"{len(tickets) - len(unique_tickets)}"
    )

    # Sorting
    sorted_tickets = sort_tickets(unique_tickets)

    print(f"\n{'SORTED TICKET REPORT':^65}")
    print("-" * 65)

    for ticket in sorted_tickets:

        print(
            f"{ticket.ticket_no} | "
            f"Priority: {ticket.priority} | "
            f"Created: {ticket.created_at}"
        )

    # Priority queue
    process_priority_queue(unique_tickets)

    # Statistics
    generate_statistics(unique_tickets)

    # Custom iterator
    print(f"\n{'UNRESOLVED TICKETS':^50}")
    print("-" * 50)

    iterator = UnresolvedTicketIterator(unique_tickets)

    for ticket in iterator:
        print(f"{ticket.ticket_no} - {ticket.summary}")


if __name__ == "__main__":
    main()
