Who owes the most, and has the borrowing moved from governments to households and firms? This dataset gives debt as a share of GDP for households, nonfinancial companies and governments in 190 economies from 1950 to 2024, from the IMF's Global Debt Database.

## What stands out

- **China's private debt has doubled since 2008.** Loans and bonds owed by Chinese households and companies rose from 104% of GDP in 2008 to 206% in 2024, far above the United States (143%).
- **American households have paid down.** US household debt peaked at 100% of GDP in 2007 and fell to 71% by 2024; in the UK it fell from 106% to 81%.
- **The heaviest household borrowers are rich and small.** Swiss households owe 128% of GDP, Canadian 103%, Dutch 97% and Korean 93%.
- **Governments took on the debt instead.** US general government debt rose from 65% of GDP in 2007 to 121% in 2024; Japan's is 237%.

## Data

- `data/debt-by-country.csv`: one row per economy and year, with household debt, nonfinancial corporate debt, private debt (loans and debt securities), general government debt and central government debt, each as a percentage of GDP.

Coverage varies by measure: household and corporate debt for 44 economies, private debt for 160, general government debt for 88 and central government debt for 174. Blank means no data.

## Method and caveats

The IMF compiles the database from national sources, the BIS, the OECD and its own data. Household and corporate debt cover all debt instruments; the private-debt measure covers only loans and debt securities, so it is narrower but available for many more economies, including China, which has no separate household and corporate series here. Definitions differ somewhat between countries (for example in how much of the public sector general government covers), so compare levels across countries with care; trends within a country are more reliable. The database is updated once a year; this copy is the September 2025 edition, with data to 2024.

## Source and licence

International Monetary Fund, [Global Debt Database](https://www.imf.org/external/datamapper/datasets/GDD) (September 2025), from the IMF DataMapper API, retrieved 19 December 2026 and archived in `archive/`.

Terms: the IMF's [Special Terms for Statistical Data](https://www.imf.org/en/About/copyright-and-terms) let users "download, extract, copy, create derivative works, publish, distribute, and use Data obtained from IMF Sites", provided the data "appear accurately with attribution to the IMF as the source" and are not altered in ways that affect their accuracy; selling IMF data as a standalone product needs the IMF's agreement. Source: International Monetary Fund, Global Debt Database, https://www.imf.org/external/datamapper/datasets/GDD. Changes made here: the five series are combined into one table and rounded to one decimal.

## Upkeep

Frozen snapshot of 19 December 2026 (Global Debt Database, September 2025 edition). `scripts/fetch.sh` downloads the series and `scripts/build.py` rebuilds the CSV.
