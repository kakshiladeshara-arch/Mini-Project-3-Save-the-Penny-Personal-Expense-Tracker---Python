"""Save the Penny: personal expense tracker with virtual pet Piggy."""
from pathlib import Path
from datetime import datetime
import pandas as pd

from expense_utils import CATEGORIES, validate_amount, validate_category, today_string

CSV_FILE = Path("data/expenses.csv")


class ExpenseTracker:
    def __init__(self, budget, csv_file=CSV_FILE):
        self.budget = validate_amount(budget)
        self.csv_file = Path(csv_file)
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        """Load this month's expenses. A missing CSV starts a fresh list."""
        if not self.csv_file.exists():
            self.expenses = []
            return
        try:
            data = pd.read_csv(self.csv_file)
            required = {"date", "amount", "category", "note"}
            if not required.issubset(data.columns):
                raise ValueError("CSV file does not contain the required columns.")
            self.expenses = data[list(["date", "amount", "category", "note"])].to_dict("records")
            for item in self.expenses:
                item["amount"] = float(item["amount"])
                item["category"] = validate_category(str(item["category"]))
        except pd.errors.EmptyDataError:
            self.expenses = []
        except (OSError, pd.errors.ParserError) as error:
            raise ValueError(f"Could not load the expense CSV: {error}")

    def add_expense(self, amount, category, note):
        amount = validate_amount(amount)
        category = validate_category(category)
        self.expenses.append({
            "date": today_string(),
            "amount": amount,
            "category": category,
            "note": note.strip()
        })
        self.save_expenses()

    def save_expenses(self):
        self.csv_file.parent.mkdir(parents=True, exist_ok=True)
        columns = ["date", "amount", "category", "note"]
        pd.DataFrame(self.expenses, columns=columns).to_csv(self.csv_file, index=False)

    def total_spent(self):
        return sum(float(item["amount"]) for item in self.expenses)

    def money_left(self):
        return self.budget - self.total_spent()

    def budget_used(self):
        return self.total_spent() / self.budget * 100

    def piggy_mood(self):
        used = self.budget_used()
        if used < 50:
            return "Happy", "Great going!"
        elif used < 80:
            return "Okay", "Keep an eye on it."
        elif used <= 100:
            return "Worried", "Slow down!"
        return "Broke", "Piggy is empty!"

    def badges(self):
        earned = []
        count = len(self.expenses)
        if count >= 1:
            earned.append("First Step")
        if count >= 10:
            earned.append("Record Keeper")
        if count >= 10 and self.budget_used() < 80:
            earned.append("Smart Saver")
        return earned

    def show_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        frame = pd.DataFrame(self.expenses)
        print(frame.to_string(index=False))

    def show_summary(self):
        print(f"Total spent : {self.total_spent():.2f}")
        print(f"Money left  : {self.money_left():.2f}")
        print(f"Budget used : {self.budget_used():.2f}%")

    def show_mood(self):
        mood, message = self.piggy_mood()
        print(f"Piggy is {mood}: {message}")

    def show_badges(self):
        earned = self.badges()
        print("Badges: " + (", ".join(earned) if earned else "None yet"))

    def pie_chart(self):
        if not self.expenses:
            print("Add at least one expense before creating the pie chart.")
            return
        frame = pd.DataFrame(self.expenses)
        category_totals = frame.groupby("category")["amount"].sum()
        import matplotlib.pyplot as plt
        Path("charts").mkdir(exist_ok=True)
        plt.figure(figsize=(7, 7))
        plt.pie(category_totals.values, labels=category_totals.index,
                autopct="%1.1f%%", startangle=90)
        plt.title("Monthly Spending by Category")
        plt.tight_layout()
        plt.savefig("charts/spending_by_category.png", dpi=300)
        plt.show()
        plt.close()
        print("Pie chart saved to charts/spending_by_category.png")


def main():
    print("===== SAVE THE PIGGY =====")
    while True:
        try:
            budget = validate_amount(input("Enter monthly budget: "))
            break
        except ValueError as error:
            print(error)

    try:
        tracker = ExpenseTracker(budget)
    except ValueError as error:
        print(error)
        return

    while True:
        print("\n===== SAVE THE PIGGY =====")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Summary")
        print("4. Piggy's mood")
        print("5. My badges")
        print("6. Pie chart")
        print("0. Save and exit")
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            try:
                amount = validate_amount(input("Enter amount: "))
                category = validate_category(input("Enter category (Food/Travel/Study/Fun/Other): "))
                note = input("Enter note: ")
                tracker.add_expense(amount, category, note)
                print("Expense added.")
            except ValueError as error:
                print(error)
        elif choice == "2":
            tracker.show_expenses()
        elif choice == "3":
            tracker.show_summary()
        elif choice == "4":
            tracker.show_mood()
        elif choice == "5":
            tracker.show_badges()
        elif choice == "6":
            tracker.pie_chart()
        elif choice == "0":
            tracker.save_expenses()
            print("Expenses saved. Thank you for using Save the Penny!")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
