# Personal Expense Tracker

A Python-based GUI app to track personal expenses, store data in JSON/CSV, and generate visual reports using Matplotlib.

## Features
- Add, view, and delete expenses
- Monthly and yearly summaries
- Category pie chart visualization
- Export data to CSV

## Installation

1. **Clone the repository**:
   git clone https://github.com/yourusername/PersonalExpenseTracker.git
Navigate into the project folder:
cd PersonalExpenseTracker
Install dependencies:
pip install -r requirements.txt

Run the app:
python python_main.py
Note: Ensure you have Python 3.7+ installed.

Project Structure
PersonalExpenseTracker/
│
├─ python_main.py          # Main script containing the GUI and logic
├─ data/                   # Folder to store expenses.json
├─ exports/                # Folder to export CSV reports
├─ requirements.txt        # List of Python dependencies
├─ README.md               # Project documentation

Tech Stack
Python
Tkinter (GUI)
Pandas (data handling)
Matplotlib (visualizations)
JSON/CSV (data storage)