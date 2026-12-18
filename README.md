# AI use and priorities in Indonesia

An independent analysis of Anthropic’s public `Your thoughts on AI` interviews. It compares what participants in Indonesia said they had recently used AI for with what they wanted AI to help change, using three World Bank income benchmarks.

In the public interviews from Indonesia, **11.04%** mentioned studying for school, compared with **4.92%** in the high-income benchmark. When asked about areas they wanted AI to help change, Indonesia had the lowest observed share among the four comparisons for **education and learning (29.13%)**, **science and technology (14.64%)**, and **healthcare (13.30%)**. Education was also among the most-mentioned priorities within Indonesia. [Results and uncertainty](RESULTS.md)

![Chart of nine priorities in Indonesia and across the three income benchmarks](figures/indonesia_income_benchmarks.png)

## Read the analysis

- [Results](RESULTS.md) has all nine categories, confidence intervals, rankings, corrected tests, and a comparison with Anthropic’s full-sample Figure 11.
- [Reproducible notebook](notebooks/indonesia_ai_interviews.ipynb) has saved outputs and runs from the aggregate CSV files in this repository.
- [Methods and data provenance](METHODS.md) describes the cohort, tests, assumptions, and raw-data rebuild.

## Reproduce the results

Use Python 3.13 from the repository root. On macOS or Linux, activate a virtual environment with `source .venv/bin/activate`. On Windows, use `./.venv/Scripts/Activate.ps1`, or run the commands using `./.venv/Scripts/python.exe`.

```sh
git clone https://github.com/Shiverion/indonesia-ai-interviews.git
cd indonesia-ai-interviews
python -m venv .venv
```

After activating the environment, install the pinned dependencies and execute the notebook. The notebook writes tables and a chart to `output/`. You can also open it interactively with `python -m jupyter lab` and select **Run All Cells**.

```sh
python -m pip install -r requirements.txt
python -m jupyter nbconvert --to notebook --execute --output-dir output --ExecutePreprocessor.timeout=180 notebooks/indonesia_ai_interviews.ipynb
```

To verify the aggregate inputs against the interviews, download the version 1 Parquet file from Anthropic, place it at `data/raw/transcripts.parquet`, and run the command below. The script prints whether both rebuilt tables match the published aggregates. [Anthropic’s data download and terms](https://institute.anthropic.com/your-thoughts-on-ai/download/)

```sh
python rebuild_inputs.py data/raw/transcripts.parquet
```

## Data credit

Interview data are from the Anthropic Institute, *What Half a Million People Want from AI* (December 2026). Anthropic licenses its public interview release under CC BY 4.0. This project aggregates selected tags by economy, joins the FY2027 income classifications, and computes interview shares and statistical comparisons. The repository contains those aggregates and selected published counts from Figure 11. Interview text and IDs stay in the source release. [Anthropic data and citation](https://institute.anthropic.com/your-thoughts-on-ai/download/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [World Bank country and lending groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups)
