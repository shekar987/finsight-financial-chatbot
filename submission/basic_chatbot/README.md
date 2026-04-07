# Task 2: Rule-Based Financial Chatbot — Documentation

**Author:** Shekar
**Task:** BCG GenAI Job Simulation — Task 2: Developing an AI-powered financial chatbot
**Scope:** Rule-based logic layer (per task brief)

---

## Overview

This is a rule-based Python chatbot that responds to predefined financial queries about **Microsoft, Apple, and Tesla** using data extracted and analysed in Task 1. The chatbot uses `if-elif-else` logic to match user input to canned responses computed from the companies' FY2021–FY2023 10-K filings (sourced from SEC EDGAR).

As outlined in the brief, this rule-based layer is one piece of a larger chatbot system — NLP, machine learning, data integration, and UX are being handled by other (simulated) team members. My focus here is on the foundational logic that ensures fast, accurate answers to common queries.

---

## How it works

1. The user is presented with a list of 5 predefined queries at startup.
2. The user types a query at the command line.
3. The `simple_chatbot()` function normalises the input (lowercase, strip whitespace) and matches it against the predefined query strings using `if-elif-else`.
4. Each matched query returns a canned response built from the `financial_data` dictionary, which holds the actual figures from the Task 1 analysis.
5. If the input doesn't match any predefined query, a fallback response lists the supported queries.
6. The conversation loop continues until the user types `exit`, `quit`, or `bye`.

---

## Supported queries

| # | Query | What it returns |
|---|---|---|
| 1 | `What is the total revenue?` | FY2023 total revenue for all three companies |
| 2 | `How has net income changed over the last year?` | FY2022 → FY2023 net income change (absolute and %) for all three companies |
| 3 | `What are the total assets?` | FY2023 total assets for all three companies |
| 4 | `How has revenue grown over the last three years?` | FY2021 → FY2023 revenue growth (absolute values and % change) |
| 5 | `What is the cash flow from operating activities?` | FY2023 operating cash flow for all three companies |

---

## Example interaction

```
You: What is the total revenue?

Bot: Total revenue for the most recent fiscal year (FY2023):
       • Apple:     $383,285M
       • Microsoft: $211,915M
       • Tesla:     $96,773M

You: How has net income changed over the last year?

Bot: Net income change from FY2022 to FY2023:
       • Microsoft: net income decreased by $377M (-0.5%) from $72,738M to $72,361M
       • Apple: net income decreased by $2,808M (-2.8%) from $99,803M to $96,995M
       • Tesla: net income increased by $2,441M (+19.4%) from $12,556M to $14,997M
```

A full transcript of all 5 queries (plus the fallback response for an unrecognised query) is in `test_results.txt`.

---

## Data source

All figures come from the companies' 10-K filings on SEC EDGAR, matching the dataset prepared in Task 1:

- **Microsoft** (fiscal year ends 30 June): FY2021, FY2022, FY2023 10-Ks
- **Apple** (fiscal year ends late September): FY2021, FY2022, FY2023 10-Ks
- **Tesla** (fiscal year ends 31 December): FY2021, FY2022, FY2023 10-Ks

> Note: Microsoft and Apple use non-calendar fiscal years, so "FY2023" means different things for different companies. The comparisons in this chatbot are fiscal-year to fiscal-year.

---

## Limitations

Being explicit about what the chatbot **can't** do is important for understanding where it fits in the broader system:

1. **Exact string matching only.** The chatbot expects the user to type one of the 5 predefined queries verbatim (case-insensitive). A question like *"What was Apple's revenue?"* won't be recognised, even though it's essentially asking query 1. Handling paraphrases and natural language variations is the job of the NLP team.

2. **No context memory.** Each query is handled independently. Follow-up questions like *"What about the year before?"* cannot resolve because the chatbot doesn't remember the previous exchange.

3. **Static dataset.** The financial data is hardcoded in the script. In production, the data integration team would connect this to a live data source (an API, database, or real-time EDGAR scraper).

4. **Limited query scope.** Only 5 queries are supported. Any question outside these — even simple ones like *"What are Apple's total liabilities?"* — returns the fallback message. The machine learning team would extend this with learned pattern matching.

5. **No ambiguity handling.** The fallback is a flat "I don't know" with a list of supported queries. A more sophisticated system would suggest the *closest* matching query ("Did you mean: 'What is the total revenue?'").

6. **No user-facing visualisation.** The output is plain text. The UX team would build interfaces (charts, tables, dashboards) on top of this logic layer.

These limitations are intentional for this task — the brief explicitly scopes this work to the rule-based logic layer, with the understanding that NLP, ML, data integration, and UX are handled separately.

---

## How to run

```bash
cd basic_chatbot
python chatbot.py
```

No external libraries required — pure Python. Type one of the 5 predefined queries (or anything else to see the fallback), and type `exit` to quit.

---

## Files in this folder

| File | Purpose |
|---|---|
| `chatbot.py` | The rule-based chatbot script with the 5 query handlers and CLI loop |
| `test_results.txt` | Output from testing all 5 predefined queries plus an unrecognised query (fallback test) |
| `README.md` | This documentation |

---

## Note on the bonus folder

The submission also includes a `bonus_finsight/` folder containing **FinSight** — an optional, more advanced version of the chatbot I built to explore how the rule-based foundation could be extended. It uses a hybrid NLP + deterministic computation architecture with a Streamlit UI, multi-turn context, source citations, and auto-generated charts. It goes beyond the brief, which is why it's clearly labelled as a bonus rather than the primary submission. See `bonus_finsight/README.md` for details.
