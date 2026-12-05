#!/usr/bin/env python3

"""
Demonstration of GEDCOM Hijri calendar support.

Usage:
    python tests/hijri_parser_demo.py example.ged '@I0001@'
"""

import argparse

from ged4py.model import Individual, Record
from ged4py.parser import GedcomReader


def show_date(title: str, event: Record | None) -> None:
    """Display the parsed calendar date."""
    print(title)
    print("-" * len(title))

    if event is None:
        print("Not present\n")
        return

    date_value = event.sub_tag_value("DATE")

    print("DateValue type :", type(date_value))
    print("repr           :", repr(date_value))
    print("str            :", date_value)

    if hasattr(date_value, "date"):
        cal = date_value.date

        print()
        print("CalendarDate")
        print("------------")
        print("Type     :", type(cal))
        print("Calendar :", cal.calendar)
        print("Year     :", cal.year)
        print("Month    :", cal.month)
        print("Day      :", cal.day)
        print("Key      :", cal.key())

    print()


def main() -> int:
    """Run the calendar demonstration."""
    args_parser = argparse.ArgumentParser(description="Inspect GEDCOM calendar dates.")

    args_parser.add_argument("gedcom_file")
    args_parser.add_argument("person_id")

    args = args_parser.parse_args()

    with GedcomReader(args.gedcom_file) as parser:
        for person in parser.records0("INDI"):
            assert isinstance(person, Individual)
            if person.xref_id != args.person_id:
                continue

            print("=" * 60)
            print("Person")
            print("=" * 60)
            print("XREF :", person.xref_id)
            print("NAME :", person.name)
            print()

            show_date("Birth", person.sub_tag("BIRT"))
            show_date("Death", person.sub_tag("DEAT"))

            return 0

    print("Person not found:", args.person_id)

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
