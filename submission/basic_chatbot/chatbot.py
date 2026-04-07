"""
BCG GenAI Job Simulation — Task 2
Rule-based Financial Chatbot

Author: Shekar
Task:   Develop a simple rule-based chatbot that answers predefined
        financial queries about Microsoft, Apple, and Tesla using the
        data extracted and analysed in Task 1.

This script implements if-else logic to match user queries to canned
responses computed from FY2021-FY2023 10-K filings.

Usage:
    python chatbot.py
"""

# ---------------------------------------------------------------------------
# Financial data (sourced from Task 1 — SEC EDGAR 10-K filings)
# All figures in USD millions unless otherwise stated.
# ---------------------------------------------------------------------------

financial_data = {
    "Microsoft": {
        2023: {"revenue": 211915, "net_income": 72361, "assets": 411976,
               "liabilities": 205753, "cash_flow": 87582},
        2022: {"revenue": 198270, "net_income": 72738, "assets": 364840,
               "liabilities": 198298, "cash_flow": 89035},
        2021: {"revenue": 168088, "net_income": 61271, "assets": 333779,
               "liabilities": 191791, "cash_flow": 76740},
    },
    "Apple": {
        2023: {"revenue": 383285, "net_income": 96995, "assets": 352583,
               "liabilities": 290437, "cash_flow": 110543},
        2022: {"revenue": 394328, "net_income": 99803, "assets": 352755,
               "liabilities": 302083, "cash_flow": 122151},
        2021: {"revenue": 365817, "net_income": 94680, "assets": 351002,
               "liabilities": 287912, "cash_flow": 104038},
    },
    "Tesla": {
        2023: {"revenue": 96773, "net_income": 14997, "assets": 106618,
               "liabilities": 43009, "cash_flow": 13256},
        2022: {"revenue": 81462, "net_income": 12556, "assets": 82338,
               "liabilities": 36440, "cash_flow": 14724},
        2021: {"revenue": 53823, "net_income": 5519, "assets": 62131,
               "liabilities": 30548, "cash_flow": 11497},
    },
}


# ---------------------------------------------------------------------------
# Rule-based chatbot
# ---------------------------------------------------------------------------

def simple_chatbot(user_query):
    """Match a predefined query string to a canned financial response."""
    query = user_query.lower().strip()

    # ---- Query 1: Total revenue (latest fiscal year) ----
    if query == "what is the total revenue?":
        return (
            "Total revenue for the most recent fiscal year (FY2023):\n"
            "  • Apple:     $383,285M\n"
            "  • Microsoft: $211,915M\n"
            "  • Tesla:     $96,773M"
        )

    # ---- Query 2: Net income change ----
    elif query == "how has net income changed over the last year?":
        # FY2022 -> FY2023 change for each company
        changes = []
        for company in ["Microsoft", "Apple", "Tesla"]:
            old = financial_data[company][2022]["net_income"]
            new = financial_data[company][2023]["net_income"]
            delta = new - old
            pct = (delta / old) * 100
            direction = "increased" if delta >= 0 else "decreased"
            changes.append(
                f"  • {company}: net income {direction} by "
                f"${abs(delta):,}M ({pct:+.1f}%) "
                f"from ${old:,}M to ${new:,}M"
            )
        return "Net income change from FY2022 to FY2023:\n" + "\n".join(changes)

    # ---- Query 3: Total assets ----
    elif query == "what are the total assets?":
        return (
            "Total assets for the most recent fiscal year (FY2023):\n"
            "  • Microsoft: $411,976M\n"
            "  • Apple:     $352,583M\n"
            "  • Tesla:     $106,618M"
        )

    # ---- Query 4: Revenue growth trend ----
    elif query == "how has revenue grown over the last three years?":
        lines = ["Revenue growth from FY2021 to FY2023:"]
        for company in ["Microsoft", "Apple", "Tesla"]:
            first = financial_data[company][2021]["revenue"]
            last = financial_data[company][2023]["revenue"]
            total_growth = ((last - first) / first) * 100
            lines.append(
                f"  • {company}: ${first:,}M → ${last:,}M "
                f"({total_growth:+.1f}% total growth)"
            )
        return "\n".join(lines)

    # ---- Query 5: Cash flow from operations ----
    elif query == "what is the cash flow from operating activities?":
        return (
            "Cash flow from operating activities for FY2023:\n"
            "  • Apple:     $110,543M\n"
            "  • Microsoft: $87,582M\n"
            "  • Tesla:     $13,256M"
        )

    # ---- Fallback ----
    else:
        return (
            "Sorry, I can only provide information on predefined queries.\n"
            "Try one of these:\n"
            "  1. What is the total revenue?\n"
            "  2. How has net income changed over the last year?\n"
            "  3. What are the total assets?\n"
            "  4. How has revenue grown over the last three years?\n"
            "  5. What is the cash flow from operating activities?"
        )


# ---------------------------------------------------------------------------
# Interactive command-line interface
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("  BCG Financial Chatbot — Task 2 Prototype")
    print("=" * 60)
    print("\nHello! I can answer predefined questions about the financial")
    print("performance of Microsoft, Apple, and Tesla (FY2021–FY2023).\n")
    print("Available queries:")
    print("  1. What is the total revenue?")
    print("  2. How has net income changed over the last year?")
    print("  3. What are the total assets?")
    print("  4. How has revenue grown over the last three years?")
    print("  5. What is the cash flow from operating activities?")
    print("\nType 'exit' or 'quit' to end the session.\n")
    print("-" * 60)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ("exit", "quit", "bye"):
            print("\nBot: Goodbye! Thank you for using the BCG Financial Chatbot.")
            break
        if not user_input:
            continue
        response = simple_chatbot(user_input)
        print(f"\nBot: {response}")


if __name__ == "__main__":
    main()
