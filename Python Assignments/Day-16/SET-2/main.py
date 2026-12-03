from collections import defaultdict
from itertools import groupby, chain, islice
from functools import reduce


# Generator: read and parse log records lazily
def read_logs(filename):
    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                parts = line.split("|")

                if len(parts) != 4:
                    raise ValueError("Incorrect number of fields")

                timestamp, service, level, response = parts

                response_time = int(response)

                if level not in {"INFO", "ERROR", "WARNING"}:
                    raise ValueError("Unknown log level")

                yield {
                    "timestamp": timestamp,
                    "hour": timestamp[:13],
                    "service": service,
                    "level": level,
                    "response_time": response_time
                }

            except (ValueError, IndexError) as error:
                print(
                    f"Malformed line {line_number} skipped: {error}"
                )


# Read all valid records
records = list(read_logs("server.log"))

print("\nVALID LOG RECORDS")
for record in records:
    print(record)


# 1. Error counts per hour using sorted() and groupby()
error_records = [
    record for record in records
    if record["level"] == "ERROR"
]

sorted_errors = sorted(
    error_records,
    key=lambda record: record["hour"]
)

print("\nERROR COUNTS PER HOUR")

for hour, group in groupby(
    sorted_errors,
    key=lambda record: record["hour"]
):
    count = sum(1 for _ in group)
    print(hour, ":", count)


# 2. chain() combines two iterables
first_part = records[:5]
second_part = records[5:]

combined_records = chain(first_part, second_part)

print("\nFIRST 10 ERROR RECORDS")

first_ten_errors = list(islice(
    (
        record for record in combined_records
        if record["level"] == "ERROR"
    ),
    10
))

for record in first_ten_errors:
    print(record)


# 3. Group errors by service using defaultdict(list)
errors_by_service = defaultdict(list)

for record in error_records:
    errors_by_service[record["service"]].append(record)

print("\nERRORS GROUPED BY SERVICE")

for service, errors in errors_by_service.items():
    print(service, ":", len(errors), "errors")


# Average response time per service using dictionary comprehension
response_times = defaultdict(list)

for record in records:
    response_times[record["service"]].append(
        record["response_time"]
    )

average_response_time = {
    service: sum(times) / len(times)
    for service, times in response_times.items()
}

print("\nAVERAGE RESPONSE TIME PER SERVICE")

for service, average in average_response_time.items():
    print(f"{service}: {average:.2f} ms")


# 4. Maximum response time using reduce()
maximum_using_reduce = reduce(
    lambda first, second: max(first, second),
    (record["response_time"] for record in records)
)

# Built-in max()
maximum_using_max = max(
    record["response_time"] for record in records
)

print("\nMAXIMUM RESPONSE TIME")
print("Using reduce():", maximum_using_reduce)
print("Using max():", maximum_using_max)


# 5. Compare comprehension and explicit loop
# Repeat valid records to create a 100,000-record test dataset.
large_records = records * (100000 // len(records))
large_records += records[:100000 - len(large_records)]

# Comprehension version
comprehension_result = [
    record["response_time"]
    for record in large_records
    if record["level"] == "ERROR"
]

# Explicit loop version
loop_result = []

for record in large_records:
    if record["level"] == "ERROR":
        loop_result.append(record["response_time"])

assert comprehension_result == loop_result

print("\n100,000 RECORD COMPARISON")
print("Total records:", len(large_records))
print("Errors found:", len(comprehension_result))
print("Both methods produce the same result.")