# Toyota Corolla data

This project asks how accurately linear and exponential models explain asset depreciation, and how asset usage relates to the fitted rate of depreciation.

The dataset covers used Toyota Corollas offered for sale in the Netherlands in late summer 2004. The verified public copy is `ToyotaCorolla.csv.gz` in version 0.2.4 of `dmba`, the companion package for *Data Mining for Business Analytics* (Shmueli et al., 2020). The cited sources describe the sample and columns. They do not identify the original listings provider or collector. [Companion package](https://pypi.org/project/dmba/0.2.4/) · [Textbook example](https://static1.squarespace.com/static/5530dddfe4b0679504639dc1/t/69651d197c318c73d95a17ac/1768234265589/Data%2BMining%2Bfor%2BBusiness%2BAnalytics%2BPYTHON.pdf#page=92) · [Variable definitions](https://gedeck.r-universe.dev/mlba/doc/manual.html#ToyotaCorolla)

| Source column | Meaning |
| --- | --- |
| `Price` | Asking price in euros |
| `Age_08_04` | Age in months in August 2004 |
| `KM` | Total odometer reading in kilometres |

From the repository folder, use Python 3.12 and run these commands to obtain the exact source copy and extract the three columns. Downloading the package with `--no-deps` avoids installing its unrelated dependencies.

```sh
python -m pip install -r requirements.txt
python -m pip download --no-deps --only-binary=:all: --dest data dmba==0.2.4
python prepare_data.py
```

The extracted three-column file, `data/ToyotaCorolla.csv`, has 1,436 rows. The SHA-256 checksum of the original decompressed file is `d98befe250777f826cf59d66fe479addb8e2bca0adb121cc63035497a5e5c51b`.
