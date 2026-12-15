# Data-Analytics

Excel, SQL and Power BI projects.

## Purpose

This repository is where I practise turning raw data into clear answers and simple reports.

## Tools

- Excel
- SQL
- Power BI
- Python (pandas and matplotlib)

## Projects

### 1. Helpdesk Ticket Analysis ([helpdesk_analysis.py](helpdesk_analysis.py))

I wanted to see what a support team can learn from its own tickets, so I built a small analysis with Python and pandas. It uses a CSV file of 40 tickets in [data/helpdesk_tickets.csv](data/helpdesk_tickets.csv). **The data is made up for practice. It is not from a real company**, and 40 tickets is a small sample, so the findings below are only an example of the method.

**What the script does**

- Counts tickets by category, priority and day of the week
- Works out the share of tickets that are resolved
- Calculates the average hours to resolve a ticket, by category
- Saves a chart of tickets by category and average resolution time

**What I found in this practice data**

- 35 of the 40 tickets (88%) are resolved. The other 5 are still open or in progress.
- Network (13 tickets) and Hardware (12 tickets) make up most of the workload.
- Hardware tickets take the longest to fix, about 18 hours on average. Account tickets are the quickest, about 3 hours.
- Thursday and Sunday have the most tickets (8 each) and Monday has the fewest (3).

**What I would do with this in a real team**

Check why hardware tickets take so long (waiting for parts? no spare machines?). Also check whether the Network tickets repeat the same problem, because a permanent fix would cut the workload a lot.

**How to run it**

1. Install Python 3.
2. Install the libraries:

   pip install pandas matplotlib

3. Download this repository, open a terminal in the folder and run:

   python helpdesk_analysis.py

4. The summary prints in the terminal and the chart is saved in the `charts` folder.

## Coming Soon

- An Excel version of the same analysis with a pivot table
- A Power BI dashboard
- Using the SQL helpdesk database from my [SQL-Practice](https://github.com/Lateef-Salaudeen/SQL-Practice) repo as the data source
