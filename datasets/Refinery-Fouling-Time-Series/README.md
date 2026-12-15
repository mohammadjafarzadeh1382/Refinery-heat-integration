# Refinery preheat-train fouling time series

**Paper:** https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/  
**DOI:** https://doi.org/10.3390/s25164936

The 2025 paper reports industrial refinery historian data comprising 61,170 observations sampled at five-minute intervals, across periods separated by an overhaul. The reported core variables include hot- and cold-side inlet/outlet temperatures and hot/cold mass flow rates.

**Use cases:** data-driven fouling detection, predictive models, and exchanger monitoring.

**Critical availability status:** a public downloadable raw file containing the reported 61,170 rows has not been verified. The paper's reported dataset must not be represented as present in this repository until the source data are actually obtained under permitted terms.

If raw data remain unavailable, any generated signal must be stored under a clearly named synthetic/scenario directory and must never be labelled measured refinery data.


## Verified time-series particulars (2025 paper)
The article specifies:
- The refinery historian covered one year of production with two regular-production periods separated by an overhaul; the model-development series is the complete post-overhaul clean-start cycle through the next shutdown.
- Sampling interval: 5 minutes; number of points: 61,170; reported duration: slightly more than seven full months.
- Six channels: hot-side inlet/outlet temperatures, cold-side inlet/outlet temperatures, hot-side mass flow and cold-side mass flow.
- Temperatures are presented in Kelvin and mass flows in kg/s in the published statistical table.
- The paper says missing values were replaced using local-window means and the time-series trends were examined; some event-like transitions are described as genuine operating dynamics, not outliers.
- Crude blends are anonymized as A–D. Associated laboratory summaries include density, basic sediments and water, asphaltene, nitrogen, salt and water content.
- Data Availability Statement: records are available on request from the corresponding authors. Corresponding author: Nikola Rimac (nrimac@fkit.unizg.hr); coauthor Željka Ujević Andrijić (zuj evic@fkit.unizg.hr—correct printed address: zujevic@fkit.unizg.hr).

When the data are received, request both source/original and preprocessed files, the imputation/outlier log, timestamps or relative time index, sensor metadata, and the crude laboratory data. Do not mistake the published means/standard deviations for the raw series.
