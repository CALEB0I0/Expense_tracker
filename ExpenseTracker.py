class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, category, amount, date):
        expense = {
            "Category": category.strip(),
            "Amount": float(amount),
            "Date": date.strip(),
        }
        self.expenses.append(expense)
        print("Expense Added")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found")
            return
        for index, item in enumerate(self.expenses):
            print(f"{index}. {item['Date']} | {item['Category']} | {item['Amount']:.2f}")

    def delete_expense(self, index):
        if 0 <= index < len(self.expenses):
            removed = self.expenses.pop(index)
            print(f"Removed: {removed['Category']} ({removed['Amount']:.2f})")
        else:
            print("Invalid expense number")

    def filter_by_category(self, category):
        target = category.strip().lower()
        print(f"\n--- Expenses for {category.strip()} ---")
        matches = [item for item in self.expenses if item["Category"].lower() == target]
        if not matches:
            print("No matching expenses found")
            return
        for item in matches:
            print(f"{item['Date']} | {item['Amount']:.2f}")

    def show_summary(self):
        total = 0.0
        category_totals = {}

        for item in self.expenses:
            amount = item["Amount"]
            cat = item["Category"]
            total += amount
            category_totals[cat] = category_totals.get(cat, 0.0) + amount

        print(f"\nTotal Spent: {total:.2f}")
        for cat, cat_total in category_totals.items():
            print(f"- {cat}: {cat_total:.2f}")

    def save_to_file(self, filename="expenses.txt"):
        with open(filename, "w", encoding="utf-8") as file:
            for item in self.expenses:
                file.write(f"{item['Category']},{item['Amount']},{item['Date']}\n")
        print("Saved to file.")

    def load_from_file(self, filename="expenses.txt"):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                self.expenses = []
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    parts = line.split(",")
                    if len(parts) == 3:
                        try:
                            self.add_expense(parts[0], float(parts[1]), parts[2])
                        except ValueError:
                            print(f"Skipping malformed row: {line}")
            print("Loaded from file.")
        except FileNotFoundError:
            print("No saved file found yet. Starting fresh.")


def main():
    tracker = ExpenseTracker()
    tracker.load_from_file()

    while True:
        print("\n1. Add 2. View 3. Delete 4. Filter 5. Summary 6. Save & Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            cat = input("Category: ")
            date = input("Date (YYYY-MM-DD): ")
            try:
                amt = float(input("Amount: "))
                tracker.add_expense(cat, amt, date)
            except ValueError:
                print("Error: Amount must be a number.")
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.view_expenses()
            try:
                idx = int(input("Enter number to delete: "))
                tracker.delete_expense(idx)
            except ValueError:
                print("Error: Please enter a valid integer.")
        elif choice == "4":
            cat = input("Enter category to filter: ")
            tracker.filter_by_category(cat)
        elif choice == "5":
            tracker.show_summary()
        elif choice == "6":
            tracker.save_to_file()
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()
