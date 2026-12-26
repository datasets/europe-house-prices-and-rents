House prices in the EU are 69% higher than in 2015, while rents are 24% higher. This dataset holds both for 29 European countries, by quarter since 2005, or since figures begin.

## What stands out

- **Homes cost almost four times as much as in 2015 in Hungary**, and three times as much in Portugal. In Lithuania, Bulgaria, Iceland, Czechia and Croatia they cost more than two and a half times as much.
- **Finland is the only country where homes cost less than in 2015.** Prices there are 14% below their 2022 peak.
- **Four more countries are still below their 2022 peak**: Luxembourg by 13%, Germany by 8%, France by 7% and Sweden by 2%.
- **Rents have outrun house prices in two countries only**, Romania (121% against 82%) and Finland.

## Data

`data/quarterly.csv`: one row per country and quarter, with an index of house prices, their change over a year, and an index of rents. The average of 2015 is 100.

## Caveats

- **Nothing here is adjusted for inflation.** Part of every rise is money losing value, above all in Turkey.
- **An index compares a country with itself.** It doesn't say where homes are dearest.
- **Rents are what tenants pay**, not what landlords ask for new lets, which can rise faster.
- **Rents and prices come from two different sources**, and rents are averaged over each quarter here.
- **Some house price figures are provisional or estimated**; the last column says which. It also marks breaks in the series (Bulgaria, Cyprus) and differing definitions (Turkey, and Norway to 2009). Rents carry no such marks here.
- **Series start in different years.** Austria, Italy, Poland and Turkey start in 2010. Icelandic rents start in January 2016, with that month as 100. Turkey stops at the end of 2024.
- **Greece and Switzerland are missing** from Eurostat's figures.
- **The United Kingdom is left out**, since Eurostat's figures for it stop in 2020. See [UK house prices](https://datahub.io/core/house-prices-uk).

## Source and licence

Eurostat, [House price index](https://doi.org/10.2908/PRC_HPI_Q) and [Harmonised index of consumer prices](https://doi.org/10.2908/PRC_HICP_MINR) (actual rentals for housing), retrieved 27 December 2026. Eurostat [allows reuse](https://ec.europa.eu/eurostat/help/copyright-notice), commercial or not, with credit; this dataset is CC BY 4.0. We joined the two and worked out the changes; Eurostat is not responsible for the result.

For about 60 countries, a longer history and prices adjusted for inflation, but no rents, see [house prices by country worldwide](https://datahub.io/core/house-prices-global). See also [households spending over 40% of income on housing](https://datahub.io/core/housing-cost-overburden) and [home ownership in Europe](https://datahub.io/core/europe-home-ownership).

## Upkeep

Updated quarterly: Eurostat publishes house prices early in January, April, July and October, about three months after the quarter ends, and a job fetches and checks them. Figures quoted here and in the chart text run to the second quarter of 2026.
