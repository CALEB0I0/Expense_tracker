# Expense Tracker CLI

A simple command-line expense tracker written in Python using object-oriented programming and local text file storage.

## Features

- **Add expenses** with a category, date (`YYYY-MM-DD`), and amount
- **View all expenses** with zero-based index numbers
- **Delete expenses** by index
- **Filter expenses** by category (case-insensitive)
- **View spending summaries** broken down by total spent and category totals
- **Persistent storage** via a local `expenses.txt` file

## Requirements

- Python 3.6+ (uses standard library only; no external dependencies)

## Usage(LINUX ENVIRONMENT) 

1. Clone or download the repository:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```

2. Run the script:
   ```bash
   python3 Expense_tracker.py
   ```

3. Choose an option from the interactive menu:
   ```text
   1. Add 2. View 3. Delete 4. Filter 5. Summary 6. Save & Exit
   Choose an option:
   ```

## Data Format

Expenses are saved on exit (Option `6`) to `expenses.txt` in the working directory using comma-separated values:

```text
Food,12.5,2026-12-19
Transport,5.0,2026-12-20
```

If `expenses.txt` does not exist when the program starts, it begins with an empty list and creates the file upon saving.

## Project Structure

```text
.
├── expense_tracker.py   # Main CLI application and ExpenseTracker class
├── expenses.txt         # Auto-generated data file (created on save)
```
