# The menu: the part the user sees and types into.

from assignment import assign_attorney
from utils import clean, parse_datetime

# All closings saved so far. (They disappear when the program closes. We fix that later.)
closings = []


def ask_text(prompt):
    """Keep asking until the user types something (not blank)."""
    while True:
        answer = input(prompt).strip()
        if answer:
            return answer
        print("This can't be empty. Please try again.")


def ask_start_time():
    """Keep asking until the user gives a valid date and time."""
    while True:
        date_text = input("Enter closing date (DD-MM-YYYY): ")
        time_text = input("Enter closing time (HH:MM, 24-hour): ")
        start = parse_datetime(date_text, time_text)
        if start is not None:
            return start
        print("Invalid date or time. Example: 01-01-2027 and 14:30. Please try again.")


def show_closing(closing, number=None):
    """Print one closing. Used by both 'View' and 'Search'."""
    if number is None:
        print("\n--- Closing ---")
    else:
        print(f"\n--- Closing #{number} ---")
    print(f"Borrower: {closing['borrower']}")
    print(f"Title Company: {closing['title_company']}")
    print(f"Date: {closing['start'].strftime('%d-%m-%Y')}")
    print(f"Time: {closing['start'].strftime('%H:%M')}")
    print(f"Property: {closing['property_county']}, {closing['property_state']}")
    print(f"Closing: {closing['closing_county']}, {closing['closing_state']}")
    print(f"Status: {closing['status']}")
    if closing["status"] == "Assigned":
        print(f"Attorney: {closing['attorney']}")
        print(f"Fee: ${closing['fee']}")
        print(f"Type: {closing['type']} Closing")
    else:
        print("Attorney: No attorney available")


def add_closing():
    """Ask for the closing details, find an attorney, and save the closing."""
    borrower = ask_text("Enter borrower name: ")
    title_company = ask_text("Enter title company: ")
    property_state = ask_text("Enter property state: ").title()
    property_county = ask_text("Enter property county: ").title()
    closing_state = ask_text("Enter closing state: ").title()
    closing_county = ask_text("Enter closing county: ").title()
    start = ask_start_time()

    result = assign_attorney(
        property_state, property_county, closing_state,
        closing_county, title_company, start, closings
    )

    closings.append({
        "borrower": borrower,
        "title_company": title_company,
        "property_state": property_state,
        "property_county": property_county,
        "closing_state": closing_state,
        "closing_county": closing_county,
        "start": start,
        "attorney": result["name"],
        "fee": result["fee"],
        "type": result["type"],
        "status": result["status"],
    })

    print("\nClosing saved.")
    if result["status"] == "Assigned":
        if result["message"]:
            print(result["message"])
        print(f"Attorney: {result['name']}")
        print(f"Fee: ${result['fee']}")
        print(f"Type: {result['type']} Closing")
    else:
        print(result["message"])


def view_closings():
    if not closings:
        print("\nNo closings available.")
        return
    for number, closing in enumerate(closings, start=1):
        show_closing(closing, number)


def search_borrower():
    name = ask_text("Enter borrower name to search: ")
    found = False
    for closing in closings:
        if clean(name) in clean(closing["borrower"]):
            found = True
            show_closing(closing)
    if not found:
        print("No closing found for that borrower.")


def show_statistics():
    if not closings:
        print("\nNo closings available.")
        return

    assigned = [c for c in closings if c["status"] == "Assigned"]
    not_assigned = len(closings) - len(assigned)
    phone = len([c for c in assigned if c["type"] == "Phone"])
    physical = len(assigned) - phone
    total_fees = sum(c["fee"] for c in assigned)

    print("\n----- Statistics -----")
    print(f"Total Closings: {len(closings)}")
    print(f"Assigned: {len(assigned)}")
    print(f"Not Assigned: {not_assigned}")
    print(f"Phone Closings: {phone}")
    print(f"Physical Closings: {physical}")
    print(f"Total Attorney Fees: ${total_fees}")
    if assigned:
        print(f"Average Fee: ${total_fees / len(assigned):.2f}")

    usage = {}
    for closing in assigned:
        name = closing["attorney"]
        usage[name] = usage.get(name, 0) + 1

    print("\nAttorney Usage:")
    for name, count in sorted(usage.items(), key=lambda item: item[1], reverse=True):
            word = "closing" if count == 1 else "closings"
            print(f"{name}: {count} {word}")


def main():
    while True:
        print("\n--- Mortgage Closing Scheduler ---")
        print("1. Add Closing")
        print("2. View Closings")
        print("3. Statistics")
        print("4. Search Borrower")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_closing()
        elif choice == "2":
            view_closings()
        elif choice == "3":
            show_statistics()
        elif choice == "4":
            search_borrower()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()