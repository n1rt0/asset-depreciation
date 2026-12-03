# Mathematical Modelling of Asset Depreciation

**A Comparative Analysis of Linear and Exponential Models**

How accurately can linear and exponential mathematical models explain asset depreciation, and how does asset usage relate to the rate of depreciation?

[Public project website](https://corolla-depreciation-study.matveyctarcov.chatgpt.site)

## Data

The study uses 1,436 Toyota Corollas offered for sale in the Netherlands in late summer 2004. It uses asking price in euros, age in months and total odometer kilometres. The public dataset is distributed with the Python edition of *Data Mining for Business Analytics* (Shmueli et al., 2020). The sample setting and variables are documented, while the original listings provider remains unverified. [Source, field definitions, and download instructions](data/README.md)

## Analyses and findings

1. **Model comparison.** Both age-only models were fitted to the same 1,436 asking prices by least squares in euros. Exponential depreciation had an in-sample RMSE of **€1,586.66**, compared with **€1,744.82** for linear depreciation. The fitted exponential rate was **0.176853 per year**, equivalent to a **16.21%** decline in fitted value over one year. [Model comparison figure (PDF)](docs/figures/price-by-age.pdf)
2. **Usage comparison.** Average annual mileage was computed for each car. The low, medium and high groups contained **332**, **830** and **274** cars, with fitted annual price declines of **15.37%**, **16.19%** and **18.50%**, respectively. Higher usage was associated with steeper fitted curves. The data are a cross-section of asking prices, and this analysis cannot establish a causal mileage effect. [Usage comparison figure (PDF)](docs/figures/value-by-usage.pdf)

## Reproduce the results

Use Python 3.12. Run the following in a terminal from the repository folder. An active virtual environment is helpful if you already use one.

```sh
python -m pip install -r requirements.txt
python -m pip download --no-deps --only-binary=:all: --dest data dmba==0.2.4
python prepare_data.py
python analyze_depreciation.py
```

The analysis prints the data checks and fitted statistics, then regenerates both figures as PDFs and PNGs. To preview the static website, open `docs/index.html` in a browser.

## Repository structure

| Path | Contents |
| --- | --- |
| `data/README.md` | Dataset provenance, field definitions and retrieval instructions |
| `prepare_data.py` | Extracts the three fields from the companion package |
| `analyze_depreciation.py` | Data checks, both analyses and figure exports |
| `requirements.txt` | Dependency versions used to reproduce the project |
| `docs/index.html`, `docs/styles.css` | Website content and styling |
| `docs/figures/` | Two PDF figures and their PNG versions for the website |
