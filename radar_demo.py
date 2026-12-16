"""Offline Opportunity Radar demonstration using fictional records."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Opportunity:
    title: str
    organization: str
    location: str
    cycle: str
    relevant: str
    eligibility: str
    application_status: str
    funding: str
    verification: str


ACCEPTABLE_FUNDING = {"paid", "fully_funded"}


def identity(record):
    fields = (
        record.organization,
        record.title,
        record.location,
        record.cycle
    )
    return tuple(
        " ".join(value.casefold().split())
        for value in fields
    )


def classify(record):
    if (
        record.relevant == "no"
        or record.eligibility == "ineligible"
        or record.application_status in {"closed", "upcoming"}
        or record.funding == "unpaid"
    ):
        return "excluded"

    if (
        record.relevant == "yes"
        and record.eligibility == "eligible"
        and record.application_status == "open"
        and record.funding in ACCEPTABLE_FUNDING
        and record.verification == "verified"
    ):
        return "matched"

    return "review"


def process(records):
    groups = {}

    for record in records:
        groups.setdefault(identity(record), []).append(record)

    result = {
        "matched": [],
        "review": [],
        "excluded": []
    }

    for group in groups.values():
        # Conflicting classifications require further review.
        statuses = {classify(record) for record in group}
        bucket = statuses.pop() if len(statuses) == 1 else "review"
        result[bucket].append(group[0])

    return result, len(records) - len(groups)


# Entirely fictional demonstration records.

SAMPLE = [
    Opportunity(
        "AI Research Internship", "Demo Institute",
        "Vienna", "2027", "yes", "eligible",
        "open", "paid", "verified"
    ),
    Opportunity(
        "AI Research Internship", "Demo Institute",
        "Vienna", "2027", "yes", "eligible",
        "open", "paid", "verified"
    ),
    Opportunity(
        "Research Fellowship", "Demo University",
        "Remote", "2027", "yes", "eligible",
        "open", "fully_funded", "verified"
    ),
    Opportunity(
        "Finance Internship", "Demo Capital",
        "London", "2027", "yes", "uncertain",
        "open", "paid", "verified"
    ),
    Opportunity(
        "Consulting Programme", "Demo Advisory",
        "Berlin", "2027", "yes", "eligible",
        "closed", "paid", "verified"
    ),
    Opportunity(
        "Startup Challenge", "Demo Ventures",
        "Remote", "2027", "yes", "eligible",
        "open", "unknown", "unverified"
    ),
]


def main():
    result, duplicates = process(SAMPLE)

    print("OPPORTUNITY RADAR - SYNTHETIC DEMO")
    print(
        f"Records: {len(SAMPLE)} | "
        f"Duplicates grouped: {duplicates}"
    )

    for bucket, records in result.items():
        print(f"\n{bucket.upper()} ({len(records)})")

        for record in records:
            print(
                f"- {record.title} | "
                f"{record.organization} | "
                f"{record.location}"
            )


if __name__ == "__main__":
    main()
