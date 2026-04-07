"""
FinSight — Financial dataset module.

All figures are sourced directly from 10-K filings on SEC EDGAR.
Values are in USD millions unless otherwise stated.

Sources:
  Microsoft  FY2021–2023 10-K (fiscal year ends 30 June)
  Apple      FY2021–2023 10-K (fiscal year ends late September)
  Tesla      FY2021–2023 10-K (fiscal year ends 31 December)

Note: Microsoft and Apple use non-calendar fiscal years. All comparisons
in this chatbot are fiscal-year to fiscal-year, not calendar-year.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class FinancialRecord:
    company: str
    ticker: str
    fiscal_year: int
    total_revenue: float          # USD millions
    net_income: float             # USD millions
    total_assets: float           # USD millions
    total_liabilities: float      # USD millions
    cash_from_operations: float   # USD millions
    source: str                   # Filing reference

    @property
    def shareholders_equity(self) -> float:
        return self.total_assets - self.total_liabilities

    @property
    def net_margin(self) -> float:
        return (self.net_income / self.total_revenue) * 100

    @property
    def debt_to_equity(self) -> float:
        equity = self.shareholders_equity
        return self.total_liabilities / equity if equity else float("inf")

    @property
    def ocf_margin(self) -> float:
        return (self.cash_from_operations / self.total_revenue) * 100

    @property
    def return_on_assets(self) -> float:
        return (self.net_income / self.total_assets) * 100


# ---------------------------------------------------------------------------
# Dataset  — figures verified against SEC EDGAR 10-K filings
# ---------------------------------------------------------------------------

DATASET: List[FinancialRecord] = [
    # ---- Microsoft (fiscal year ends June 30) ----
    FinancialRecord(
        company="Microsoft", ticker="MSFT", fiscal_year=2023,
        total_revenue=211_915, net_income=72_361,
        total_assets=411_976, total_liabilities=205_753,
        cash_from_operations=87_582,
        source="MSFT 10-K FY2023, filed 2023-07-27",
    ),
    FinancialRecord(
        company="Microsoft", ticker="MSFT", fiscal_year=2022,
        total_revenue=198_270, net_income=72_738,
        total_assets=364_840, total_liabilities=198_298,
        cash_from_operations=89_035,
        source="MSFT 10-K FY2022, filed 2022-07-28",
    ),
    FinancialRecord(
        company="Microsoft", ticker="MSFT", fiscal_year=2021,
        total_revenue=168_088, net_income=61_271,
        total_assets=333_779, total_liabilities=191_791,
        cash_from_operations=76_740,
        source="MSFT 10-K FY2021, filed 2021-07-29",
    ),
    # ---- Apple (fiscal year ends late September) ----
    FinancialRecord(
        company="Apple", ticker="AAPL", fiscal_year=2023,
        total_revenue=383_285, net_income=96_995,
        total_assets=352_583, total_liabilities=290_437,
        cash_from_operations=110_543,
        source="AAPL 10-K FY2023, filed 2023-11-03",
    ),
    FinancialRecord(
        company="Apple", ticker="AAPL", fiscal_year=2022,
        total_revenue=394_328, net_income=99_803,
        total_assets=352_755, total_liabilities=302_083,
        cash_from_operations=122_151,
        source="AAPL 10-K FY2022, filed 2022-10-28",
    ),
    FinancialRecord(
        company="Apple", ticker="AAPL", fiscal_year=2021,
        total_revenue=365_817, net_income=94_680,
        total_assets=351_002, total_liabilities=287_912,
        cash_from_operations=104_038,
        source="AAPL 10-K FY2021, filed 2021-10-29",
    ),
    # ---- Tesla (fiscal year ends December 31) ----
    FinancialRecord(
        company="Tesla", ticker="TSLA", fiscal_year=2023,
        total_revenue=96_773, net_income=14_997,
        total_assets=106_618, total_liabilities=43_009,
        cash_from_operations=13_256,
        source="TSLA 10-K FY2023, filed 2024-01-29",
    ),
    FinancialRecord(
        company="Tesla", ticker="TSLA", fiscal_year=2022,
        total_revenue=81_462, net_income=12_556,
        total_assets=82_338, total_liabilities=36_440,
        cash_from_operations=14_724,
        source="TSLA 10-K FY2022, filed 2023-01-31",
    ),
    FinancialRecord(
        company="Tesla", ticker="TSLA", fiscal_year=2021,
        total_revenue=53_823, net_income=5_519,
        total_assets=62_131, total_liabilities=30_548,
        cash_from_operations=11_497,
        source="TSLA 10-K FY2021, filed 2022-02-07",
    ),
]


# Company aliases for flexible NLP matching
COMPANY_ALIASES: Dict[str, str] = {
    "microsoft": "Microsoft", "msft": "Microsoft", "ms": "Microsoft",
    "apple": "Apple", "aapl": "Apple",
    "tesla": "Tesla", "tsla": "Tesla",
}

# Metric synonyms — maps natural language to canonical field names
METRIC_ALIASES: Dict[str, str] = {
    "revenue": "total_revenue", "sales": "total_revenue", "top line": "total_revenue",
    "turnover": "total_revenue", "total revenue": "total_revenue",
    "net income": "net_income", "profit": "net_income", "earnings": "net_income",
    "bottom line": "net_income", "net profit": "net_income",
    "assets": "total_assets", "total assets": "total_assets",
    "liabilities": "total_liabilities", "debt": "total_liabilities",
    "total liabilities": "total_liabilities",
    "equity": "shareholders_equity", "shareholders equity": "shareholders_equity",
    "book value": "shareholders_equity",
    "cash flow": "cash_from_operations", "ocf": "cash_from_operations",
    "operating cash flow": "cash_from_operations",
    "cash from operations": "cash_from_operations",
    "margin": "net_margin", "net margin": "net_margin",
    "profit margin": "net_margin", "profitability": "net_margin",
    "debt to equity": "debt_to_equity", "leverage": "debt_to_equity",
    "d/e": "debt_to_equity", "gearing": "debt_to_equity",
    "ocf margin": "ocf_margin", "cash conversion": "ocf_margin",
    "roa": "return_on_assets", "return on assets": "return_on_assets",
}

METRIC_DISPLAY: Dict[str, str] = {
    "total_revenue": "Total Revenue",
    "net_income": "Net Income",
    "total_assets": "Total Assets",
    "total_liabilities": "Total Liabilities",
    "shareholders_equity": "Shareholders' Equity",
    "cash_from_operations": "Cash from Operations",
    "net_margin": "Net Margin",
    "debt_to_equity": "Debt-to-Equity Ratio",
    "ocf_margin": "Operating Cash Flow Margin",
    "return_on_assets": "Return on Assets",
}

IS_RATIO_METRIC = {"net_margin", "debt_to_equity", "ocf_margin", "return_on_assets"}


def get_records(company: str = None, year: int = None) -> List[FinancialRecord]:
    rows = DATASET
    if company:
        rows = [r for r in rows if r.company == company]
    if year:
        rows = [r for r in rows if r.fiscal_year == year]
    return rows


def available_companies() -> List[str]:
    return sorted({r.company for r in DATASET})


def available_years() -> List[int]:
    return sorted({r.fiscal_year for r in DATASET})
