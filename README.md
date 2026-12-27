Who owes the most, and has the borrowing moved from governments to households and firms? This dataset gives debt as a share of GDP for households, nonfinancial companies and governments in 190 economies from 1950 to 2024, from the IMF's Global Debt Database.

## What stands out

- **China's private debt has nearly doubled since 2008.** Loans and bonds owed by Chinese households and companies rose from 104% of GDP in 2008 to 206% in 2024, far above the United States (143%). Household debt more than tripled, from 18% to 61% of GDP; company debt rose from 86% to 144%.
- **American household debt has shrunk relative to the economy.** Counting all instruments, it peaked at 100% of GDP in 2007 and fell to 71% by 2024 (from 98% to 69% on loans and debt securities alone); in the UK it went from 106% in 2007 to 81%.
- **The heaviest household borrowers are rich countries.** On loans and debt securities, Swiss households owe 125% of GDP, Australian 112%, Canadian 100% and Dutch 94%.
- **Meanwhile government debt rose.** US general government debt went from 65% of GDP in 2007 to 121% in 2024; Japan's is 237%.

## Data

- `data/debt-by-country.csv`: one row per economy and year, with household and nonfinancial corporate debt (all instruments, and loans and debt securities only), private debt (loans and debt securities), general government debt and central government debt, each as a percentage of GDP.

Coverage varies by measure: household and corporate debt on all instruments for 44 economies, mostly advanced; on loans and debt securities for 86, including China and Australia; private debt for 160, general government debt for 88 and central government debt for 174. Blank means no data.

## Method and caveats

The IMF compiles the database from national sources, the BIS, the OECD and its own data. The all-instruments measures add other liabilities such as trade credit to loans and debt securities; the loans-and-securities measures are narrower but available for more economies. The database also has total private debt on all instruments and public-sector debt for a few economies, not included here. Definitions differ somewhat between countries (for example in how much of the public sector general government covers), so compare levels across countries with care; trends within a country are more reliable. One value looks wrong at source: Taiwan's central government debt jumps from 26% of GDP in 2023 to 245% in 2024, while its general government debt, which includes central government, is 26%. It is kept as the IMF gives it; do not use it. The database is updated once a year; this copy is the September 2025 edition, with data to 2024.

## Source and licence

International Monetary Fund, [Global Debt Database](https://www.imf.org/external/datamapper/datasets/GDD) (September 2025), from the IMF DataMapper API, retrieved 19 December 2026 and archived in `archive/`.

Terms: the IMF's [Special Terms for Statistical Data](https://www.imf.org/en/About/copyright-and-terms) let users "download, extract, copy, create derivative works, publish, distribute, and use Data obtained from IMF Sites", provided the data "appear accurately with attribution to the IMF as the source" and are not intentionally altered in ways that affect their nature or accuracy; anyone passing the data on should make reasonable efforts to pass these terms on too (please do), anyone selling it as a standalone product must tell buyers it is free from the IMF, and other commercial reuse needs a request to copyright@imf.org. Source: International Monetary Fund, Global Debt Database, https://www.imf.org/external/datamapper/datasets/GDD. Changes made here: the seven series are combined into one table and rounded to one decimal.

## Upkeep

Frozen snapshot of 19 December 2026 (Global Debt Database, September 2025 edition). `scripts/fetch.sh` downloads the seven series (nine small API requests) and `scripts/build.py` rebuilds the CSV.
