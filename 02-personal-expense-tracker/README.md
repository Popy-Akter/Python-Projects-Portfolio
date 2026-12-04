# Personal Expense Tracker

A command-line expense tracker built with Python. It records daily expenses, stores them in JSON, and summarizes spending.

## Features

- Add an expense with a description, category, amount, and date
- View expense history
- Calculate total spending
- Summarize spending by category
- Save records in `expenses.json`

## Requirements

- Python 3.8 or later
- No third-party packages required

## How to run

Open a terminal in this folder and run:

```bash
python expense_tracker.py
```

On some Windows setups, use `py expense_tracker.py`.

The program creates `expenses.json` automatically when you save your first expense.

## Concepts practiced

- Functions
- Lists and dictionaries
- Loops and conditional statements
- JSON file handling
- Exception handling
- Working with dates

## Example

```text
====== PERSONAL EXPENSE TRACKER ======
1. Add expense
2. View expense history
3. Show total expenses
4. Show totals by category
5. Exit
Choose an option (1-5): 1
Description: Lunch
Category (Food/Transport/Bills/Other): Food
Amount: 250
Expense saved successfully!
```

## Future improvements

- Monthly budget limits and alerts
- Monthly reports
- Charts to visualize spending
- Export reports to CSV
