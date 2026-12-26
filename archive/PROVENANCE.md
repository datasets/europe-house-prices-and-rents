# Provenance

`prc_hpi_q.tsv.gz` (sha256 313ae6bf0e64bd82c9934f10683e2c6721a4c632e9233a589c708a191302def4): first of two Eurostat tables, both taken from its API on 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`:

- `prc_hpi_q.tsv.gz`: House price index, quarterly (prc_hpi_q, https://doi.org/10.2908/PRC_HPI_Q), all homes (TOTAL), 2015 = 100, to the second quarter of 2026.
- `prc_hicp_minr-cp041.tsv.gz`: Harmonised index of consumer prices, monthly (prc_hicp_minr, https://doi.org/10.2908/PRC_HICP_MINR), actual rentals for housing (CP041), 2015 = 100, to November 2026.

They are snapshots; the scheduled job updates `data/` only.

Licence: Eurostat allows reuse, commercial or not, with credit (https://ec.europa.eu/eurostat/help/copyright-notice). This dataset is CC BY 4.0. Eurostat is not responsible for the result.

Changes made: the two joined into one row per country and quarter; rents averaged over the quarter's three months; change on a year before worked out; older make-ups of the EU and euro area, and the UK (which stops in 2020), left out. No figure altered.
