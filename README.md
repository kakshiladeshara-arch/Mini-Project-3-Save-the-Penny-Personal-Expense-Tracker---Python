# Save the Penny — Personal Expense Tracker

A menu-driven Python expense tracker with a virtual pet named **Piggy**. Piggy's mood
changes according to the percentage of the monthly budget spent. The application records
expenses, awards badges, stores transactions in CSV and plots spending by category.

## Features

- Enter a monthly budget (must be greater than zero).
- Add expenses with amount, category, note and automatically saved date.
- Categories: Food, Travel, Study, Fun and Other.
- Display all saved expenses.
- Calculate total spent, money remaining and budget usage percentage.
- Piggy mood: Happy, Okay, Worried or Broke.
- Earn First Step, Record Keeper and Smart Saver badges.
- Create a pie chart of spending by category.
- Save and reload expenses using a CSV file.
- Validate amounts and categories and handle missing/invalid files.

## Piggy mood rules

| Budget used | Mood | Message |
|---|---|---|
| Below 50% | Happy | Great going! |
| 50% to below 80% | Okay | Keep an eye on it. |
| 80% to 100% | Worried | Slow down! |
| Above 100% | Broke | Piggy is empty! |

## Badge rules

- **First Step:** Add your first expense.
- **Record Keeper:** Add 10 expenses.
- **Smart Saver:** Add at least 10 expenses and use less than 80% of the budget.

## Project structure

```text
save-the-penny/
├── piggy_tracker.py
├── expense_utils.py
├── requirements.txt
├── README.md
├── EXPECTED_OUTPUT.txt
├── data/
│   ├── expenses.csv
│   └── sample_expenses.csv
├── charts/
│   └── spending_by_category.png
└── screenshots/
    ├── menu_and_summary.png
    └── piggy_mood_and_badges.png
```

## How to run

1. Install Python 3.9 or newer.
2. Open a terminal in this project folder.
3. Install packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run:

   ```bash
   python piggy_tracker.py
   ```

5. Enter a monthly budget, then select an option from the menu.
6. Choose `0` to save and exit.

The program loads `data/expenses.csv` at startup. The included CSV is sample data
for demonstration. Keep a separate CSV for each month if you want to preserve
individual monthly records; the assignment assumes one CSV represents one month.

## Implementation

- `piggy_tracker.py`: `ExpenseTracker` class, CSV persistence, summary, mood, badges,
  pie chart and interactive menu.
- `expense_utils.py`: user-defined module for categories, validation and date helper.
- `data/expenses.csv`: included demo expense records.
- `charts/spending_by_category.png`: sample output pie chart.

## Sample output

See [`EXPECTED_OUTPUT.txt`](EXPECTED_OUTPUT.txt) for the sample summary, Piggy mood
and badges based on the included demo CSV.
