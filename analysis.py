"""
IT Support Ticket Analysis
--------------------------
Uses pandas to answer key questions about FreshService ticket data.
"""

import pandas as pd


df = pd.read_csv("tickets.csv")


# ── Q1: Tickets assigned to each technician (highest to lowest) ───────────────

def tickets_per_technician():
    return df["assigned_to"].value_counts()


# ── Q2: Most common ticket category ───────────────────────────────────────────

def most_common_category():
    return df["category"].value_counts().idxmax()


# ── Q3: Open vs Resolved ticket counts ────────────────────────────────────────

def tickets_by_status():
    return df["status"].value_counts()


# ── Q4: Branch with the most High-priority tickets ────────────────────────────

def branch_with_most_high_priority():
    high_priority = df[df["priority"] == "High"]
    return high_priority["branch"].value_counts().idxmax()


# ── Main: Run all analyses and print results ───────────────────────────────────

def main():
    print("=" * 50)
    print("   IT SUPPORT TICKET ANALYSIS REPORT")
    print("=" * 50)

    print("\n[Q1] Tickets Assigned to Each Technician (Highest to Lowest)")
    print("-" * 50)
    print(tickets_per_technician().to_string())

    print("\n[Q2] Most Common Ticket Category")
    print("-" * 50)
    print(most_common_category())

    print("\n[Q3] Open vs Resolved Tickets")
    print("-" * 50)
    print(tickets_by_status().to_string())

    print("\n[Q4] Branch with the Most High-Priority Tickets")
    print("-" * 50)
    print(branch_with_most_high_priority())

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
