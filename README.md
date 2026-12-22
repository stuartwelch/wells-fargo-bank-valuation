# Wells Fargo: valuing a bank on its returns

An excess-return model on tangible book value, with eight bank health checks and a market-implied ROTCE solve.

**[Project page](https://stuartwelch.github.io/projects/wells-fargo.html)** | **[Portfolio](https://stuartwelch.github.io/)** | **[Methodology](METHODOLOGY.md)** | **[Data sources](DATA_SOURCES.md)** | **[Verification](VERIFICATION.md)**

## Summary

Base value is $89.18 a share against a $73.94 price, 21% upside. That clears the 20% buy threshold by less than one point, which makes it a close call.

| Company | Method | Price | Bear | Base | Bull | Base vs. price | Model signal | Valued |
|---|---|---:|---:|---:|---:|---:|---|---|
| Wells Fargo (WFC) | Excess return | $73.94 | $66.22 | $89.18 | $108.18 | +21% | BUY | Dec 14, 2026 |

## Key findings

- **What the price assumes:** The price implies a long-run ROTCE near 13.0%, against a base case of 15.0%.
- **What failed:** Net interest margin, 2.43% against a 2.50% benchmark. The other seven checks pass.
- **How firm it is:** 19 of 25 cost of equity and ROTCE combinations land above the price, but the call changes under some scenario weightings.

## Download the workbooks

| File | Contents |
|---|---|
| [WFC_Bank_Valuation.xlsx](https://github.com/stuartwelch/wells-fargo-bank-valuation/raw/main/workbooks/WFC_Bank_Valuation.xlsx) | Bank valuation model |

## Screenshots

**Excess-return build and value per share**

![Excess-return build and value per share](screenshots/WFC_Bank_Valuation_Valuation.png)

**Eight bank health checks**

![Eight bank health checks](screenshots/WFC_Bank_Valuation_Health.png)

**Sensitivity to cost of equity, ROTCE and growth**

![Sensitivity to cost of equity, ROTCE and growth](screenshots/WFC_Bank_Valuation_Sensitivity.png)

## Limitations

- Long-run ROTCE of 15.0% is higher than any full year from 2023 to 2025 (13.1%, 13.4%, 14.6%).
- CET1 of 10.0% is at the low end of management's target range while risk-weighted assets are growing.
- Fourth-quarter buybacks were not disclosed at the valuation date, so none are modeled.
- Stuart Welch worked at Wells Fargo in customer service in 2021 and 2022. This analysis uses public filings only.

## How to use a workbook

1. Download the file and open it in Excel. Click **Enable Editing** if prompted.
2. Start on **Summary**, then **Decision** for the full reasoning.
3. Change the yellow cells on **Inputs** or **Scenarios**. Everything else updates.
4. Check **Validation** before relying on a result. **Sources** logs where each input came from.

## About

Built by Stuart Welch. [LinkedIn](https://www.linkedin.com/in/stuartwwelch/) | [Portfolio](https://stuartwelch.github.io/)

Educational analysis based on public information. Not investment advice. Results are dated and depend on the assumptions shown.
