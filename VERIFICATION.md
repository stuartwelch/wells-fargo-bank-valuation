# Verification

Checked December 22, 2026, on the files in this repository.

| Test | Result |
|---|---|
| Full recalculation in a second spreadsheet engine (LibreOffice) against saved Excel values | 0 differences |
| Formula errors (#REF!, #DIV/0!, #VALUE!, #N/A) | 0 |
| Scenario values (base value for comparables) rebuilt in Python from the model inputs | Match to 4 decimals |
| Macros, external links, cell comments | None |
| Confidential or personal financial data | None found |

## Independent rebuild

The scripts in [`verification/`](verification/) reimplement the discounting and value math without calling any Excel formula. They read the forecast drivers from the workbook, so they test the calculation and not the judgment behind the assumptions.

```
WFC ke 0.092324 0.09232368 TBVPS 44.5633853718743
   Bear 66.2158 66.2158
   Base 89.1758 89.1758
   Bull 108.1806 108.1806
```

To rerun: `pip install openpyxl`, then `python verification/<script>.py`.

## Inputs traced to the filing

A sample of key inputs was compared with the source document. All agreed.

| Item | Filing value |
|---|---:|
| Tangible common equity | \$133,447mm |
| Common shares, period end | 3,001.6mm |
| Tangible book value per share | \$44.46 |
| ROTCE, third quarter 2026 | 16.3% |
| CET1 ratio, Standardized | 10.0% |
| Diluted EPS, last four quarters | \$1.87 + \$2.00 + \$1.60 + \$1.62 = \$7.09 |

Source: [Wells Fargo 3Q26 Quarterly Supplement, Form 8-K Exhibit 99.2](https://www.sec.gov/Archives/edgar/data/72971/000007297126000318/wfc3qer10-13x26ex992xsuppl.htm)

Other inputs, including market estimates, rely on the source log and were not all re-traced.
