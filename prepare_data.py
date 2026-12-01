"""Extract the three project columns from the textbook's downloadable dataset."""

import gzip
from pathlib import Path
from zipfile import ZipFile

import pandas as pd

data_folder = Path(__file__).resolve().parent / "data"
wheel = data_folder / "dmba-0.2.4-py3-none-any.whl"

# A wheel is a ZIP archive. The dataset inside it is compressed with gzip.
with ZipFile(wheel) as package:
    with gzip.open(package.open("dmba/csvFiles/ToyotaCorolla.csv.gz"), "rt",
                   encoding="latin-1") as source:
        cars = pd.read_csv(source, usecols=["Price", "Age_08_04", "KM"])

cars.to_csv(data_folder / "ToyotaCorolla.csv", index=False)
print(f"Extracted {len(cars):,} rows to data/ToyotaCorolla.csv.")
