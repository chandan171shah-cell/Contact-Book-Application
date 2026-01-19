import csv
import os
import sys
from typing import Dict, List

CSV_FILE = "contacts.csv"
FIELDNAMES = ["Name", "Phone", "Email", "Address"]


def ensure_storage() -> None:
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def add_contact(contact: Dict[str, str]) -> None:
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow(contact)


def read_all_contacts() -> List[Dict[str, str]]:
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_all_contacts(contacts: List[Dict[str, str]]) -> None:
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(contacts)


def view_contacts() -> None:
    contacts = read_all_contacts()
    if not contacts:
        print("No contacts saved yet.")
        return

    widths = {k: max(len(k), *(len(row.get(k, "")) for row in contacts)) for k in FIELDNAMES}
    sep = " | "
    header = sep.join(k.ljust(widths[k]) for k in FIELDNAMES)
    print(header)
    print("-" * len(header))
    for row in contacts:
        print(sep.join(row.get(k, "").ljust(widths[k]) for k in FIELDNAMES))


def search_contacts(term: str) -> List[Dict[str, str]]:
    term = term.lower()
    return [
        row for row in read_all_contacts()
        if any(term in (row.get(k, "") or "").lower() for k in FIELDNAMES)
    ]


def delete_contact(term: str) -> int:
    contacts = read_all_contacts()
    remaining = []
    deleted = 0

    term = term.lower()
    for c in contacts:
        if any(term == (c.get(k, "") or "").lower() for k in FIELDNAMES):
            deleted += 1
        else:
            remaining.append(c)

    if deleted > 0:
        write_all_contacts(remaining)

    return deleted


def input_nonempty(prompt: str) -> str:
    while True:
        v = input(prompt).strip()
        if v:
            return v
        print("Please enter a value.")


def valid_phone(phone: str) -> bool:
    cleaned = phone.replace("+", "").replace("-", "").replace(" ", "")
    return cleaned.isdigit() and 5 <= len(cleaned) <= 15


def prompt_add_contact() -> None:
    print("Add New Contact")
    name = input_nonempty("Name: ")
    while True:
        phone = input_nonempty("Phone: ")
        if valid_phone(phone):
            break
        print("Enter a valid phone number.")
    email = input("Email (optional): ").strip()
    address = input("Address (optional): ").strip()

    add_contact({"Name": name, "Phone": phone, "Email": email, "Address": address})
    print(f"Contact '{name}' saved.")


def prompt_search() -> None:
    term = input_nonempty("Search term: ")
    results = search_contacts(term)
    if not results:
        print("No matching contacts found.")
        return

    widths = {k: max(len(k), *(len(row.get(k, "")) for row in results)) for k in FIELDNAMES}
    sep = " | "
    header = sep.join(k.ljust(widths[k]) for k in FIELDNAMES)
    print(header)
    print("-" * len(header))
    for row in results:
        print(sep.join(row.get(k, "").ljust(widths[k]) for k in FIELDNAMES))


def prompt_delete_contact() -> None:
    term = input_nonempty("Enter Name / Phone / Email to delete: ")
    deleted = delete_contact(term)
    if deleted:
        print(f"{deleted} contact(s) deleted successfully.")
    else:
        print("No contact found with given detail.")


def main_menu() -> None:
    ensure_storage()
    while True:
        print("\nContact Book")
        print("1. Add contact")
        print("2. View all contacts")
        print("3. Search contacts")
        print("4. Delete contact")
        print("5. Exit")

        choice = input("Choose an option [1-5]: ").strip()

        if choice == "1":
            prompt_add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            prompt_search()
        elif choice == "4":
            prompt_delete_contact()
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting.")
        sys.exit(0)