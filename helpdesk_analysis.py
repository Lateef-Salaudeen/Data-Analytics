"""
Helpdesk ticket analysis

I wrote this to practise data analysis with pandas. It reads a CSV file of
IT support tickets, prints a short summary and saves two charts.
The ticket data is made up for practice, it is not from a real company.

Run it with:  python helpdesk_analysis.py
"""

import os

try:
    import pandas as pd
    import matplotlib.pyplot as plt
except ImportError:
    print("This script needs pandas and matplotlib.")
    print("Open Command Prompt and install them with:")
    print()
    print("    pip install pandas matplotlib")
    input("\nPress Enter to close this window...")
    raise SystemExit

DATA_FILE = "data/helpdesk_tickets.csv"


def load_data(path):
    # read the csv and turn the date column into real dates
    df = pd.read_csv(path, parse_dates=["created_date"])
    return df


def print_summary(df):
    total = len(df)
    resolved = df[df["status"] == "Resolved"]
    resolved_rate = len(resolved) / total * 100

    print("=== Helpdesk Ticket Summary ===")
    print(f"Total tickets: {total}")
    print(f"Resolved: {len(resolved)} ({resolved_rate:.0f}%)")
    print(f"Still open or in progress: {total - len(resolved)}")
    print()

    print("Tickets by category:")
    print(df["category"].value_counts().to_string())
    print()

    print("Tickets by priority:")
    print(df["priority"].value_counts().to_string())
    print()

    # average hours to fix, only for tickets that are resolved
    avg_hours = resolved.groupby("category")["hours_to_resolve"].mean().round(1)
    print("Average hours to resolve, by category:")
    print(avg_hours.sort_values(ascending=False).to_string())
    print()

    # which day of the week gets the most tickets
    df = df.assign(weekday=df["created_date"].dt.day_name())
    print("Tickets by day of the week:")
    print(df["weekday"].value_counts().to_string())


def make_charts(df):
    resolved = df[df["status"] == "Resolved"]
    counts = df["category"].value_counts()
    avg_hours = (
        resolved.groupby("category")["hours_to_resolve"].mean().sort_values()
    )

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))

    counts.plot(kind="bar", ax=axes[0], color="#4C72B0")
    axes[0].set_title("Tickets by category")
    axes[0].set_xlabel("")
    axes[0].set_ylabel("Number of tickets")
    axes[0].tick_params(axis="x", rotation=30)

    avg_hours.plot(kind="barh", ax=axes[1], color="#DD8452")
    axes[1].set_title("Average hours to resolve")
    axes[1].set_xlabel("Hours")
    axes[1].set_ylabel("")

    plt.tight_layout()
    os.makedirs("charts", exist_ok=True)
    plt.savefig("charts/helpdesk_overview.png", dpi=120)
    print()
    print("Chart saved to charts/helpdesk_overview.png")


def main():
    df = load_data(DATA_FILE)
    print_summary(df)
    make_charts(df)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Something went wrong:", error)
    # keeps the window open when the file is opened by double-click
    input("\nPress Enter to close this window...")
