# FinSight: a grounded financial chatbot

A Python chatbot that answers questions about the 10-K filings of Microsoft, Apple and Tesla (FY2021–FY2023). **Every number it gives is computed from the dataset, never generated**, and each answer cites the filing it came from.

I built it for **BCG's GenAI Job Simulation (Task 2) on Forage**, then extended it beyond the brief.

## What's in this repository

| Folder | What it is |
| --- | --- |
| [`submission/basic_chatbot/`](submission/basic_chatbot/) | The required deliverable: a rule-based Python chatbot for a fixed set of financial questions. `test_results.txt` shows its answers. |
| [`submission/bonus_finsight/`](submission/bonus_finsight/) | The extended version, with a Streamlit UI. |

## How FinSight works

```
Question ─▶ QueryParser ─▶ context ─▶ intent dispatcher ─▶ computation engine ─▶ answer + sources + chart
            (intent, company,  (follow-ups)  (lookup, growth, compare,   (pandas, deterministic)
             metric, year)                    rank, trend, summary)
```

- **Parsing:** a rule-based query parser (keywords, aliases and regular expressions) picks out the intent, company, metric and year. It handles tickers (MSFT, AAPL, TSLA), synonyms ("profit" means net income) and phrases like "last year".
- **Calculation:** a deterministic engine works every figure out in Python, including derived metrics such as net margin, debt-to-equity and year-over-year growth.
- **Follow-ups:** after "What was Apple's revenue in 2023?", you can ask "What about 2022?"
- **Honest answers:** an answer cites its source and says so plainly when a question falls outside the dataset.

## Running it

```bash
cd submission/bonus_finsight
pip install -r requirements.txt   # streamlit, pandas
streamlit run app.py
```

> Known gap: `chatbot.py` imports a `communication` module that isn't committed to this repository yet, so the Streamlit app won't start until it's added.

The basic chatbot runs with `python submission/basic_chatbot/chatbot.py`.

## Author

**Soma Shekar Keesari** · [LinkedIn](https://www.linkedin.com/in/shekar-keesari/) · [Portfolio](https://shekar-portfolio-eight.vercel.app/)
