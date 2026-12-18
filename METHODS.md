# Methods and reproducibility

## Interview data and tag definitions

Anthropic used a conversational interviewer with Claude users. The public release contains **187,098 interviews** with participant permission. The study used two prompts:

- **Recent use.** `What they used AI for` includes `Learning and research > Studying for school`, plus the broader `Learning and research` and `Software and automation` categories.
- **Desired change.** `The part of life they'd like changed` supplies the nine top-level categories. The released tag `Health care` is displayed as *Healthcare*, matching Anthropic’s chart. `Other` contributes to tag coverage. Each distinct label counts once per interview, and an interview can contribute to several categories.

The data measure what was mentioned and tagged in these interviews. The sample is shaped by Claude use, participation, consent to release, interview language, question wording, and tag assignment. The percentages have no population weights. [Public dataset and tag definitions](https://institute.anthropic.com/your-thoughts-on-ai/download/) · [Anthropic’s study methods](https://institute.anthropic.com/your-thoughts-on-ai/about/)

## Cohort and denominators

1. Include named economies with at least **50 interviews tagged for the desired-change prompt**. This yields **121 economies**, including Indonesia and Réunion.
2. For each category, divide the number of interviews with that tag by **all public interviews in the economy**. Use the same cohort and denominator for the recent-use figures. Include interviews with skipped or untagged answers in the denominator.
3. Use World Bank FY2027 groups, combining lower-middle and upper-middle into the middle-income benchmark. Hold Indonesia out of every reference average. Include Réunion in country ranks. It lacks a World Bank income classification in this analysis.
4. Calculate the arithmetic mean of economy percentages within each reference group. There are **50 high-income economies (114,310 interviews), 62 middle-income economies (67,656), and 7 low-income economies (1,034)**. Indonesia contributes **2,781 interviews**. All seven low-income economies in this cohort are in Sub-Saharan Africa.
5. Rank economy percentages from largest to smallest and assign equal ranks to equal rates. Worldwide public totals also include interviews with a pooled region code or no usable country code.

The notebook checks ranks at thresholds of 50, 100, and 200 tagged interviews. It also recalculates rates using only tagged answers. At the 200-tag threshold only one low-income economy remains. [World Bank classifications](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups)

## Statistical tests and intervals

- **Intervals.** Economy-level percentages use 95% Wilson binomial intervals. Group means use 95% t intervals from variation among economy estimates. These quantify uncertainty conditional on the analytical sample.
- **Income comparisons.** Welch’s three-group test and a Kruskal–Wallis sensitivity check use economy-level rates. Pairwise Welch tests report the difference in percentage points, its 95% interval, and Hedges’ g. A separate contrast compares the middle-income mean to the midpoint of the other two groups.
- **Indonesia versus income benchmarks.** Combine Indonesia’s binomial variance with each reference mean’s between-economy variance. Calculate a Welch–Satterthwaite interval for the difference, with Indonesia minus the benchmark as the sign convention.
- **Comparing topics within Indonesia.** An exact two-sided McNemar test compares paired category indicators for the same interviews. The bundled data retain only counts of interviews that named one of the two categories.
- **Multiplicity.** Holm correction is applied separately to nine Welch omnibus tests, nine rank tests, nine midpoint tests, 27 pairwise income tests, 27 Indonesia-versus-income tests, and 36 within-Indonesia topic pairs. Individual confidence intervals are unadjusted. The aligned recent-use benchmarks are descriptive.

## Input files and audit trail

| File | Contents and origin |
|---|---|
| [economy_tag_counts.csv](data/economy_tag_counts.csv) | One row per country or pooled geography code, including the unlocated code. Counts come from the official Parquet file and cover the nine prioritized domains and three recent-use tags. |
| [indonesia_paired_counts.csv](data/indonesia_paired_counts.csv) | Discordant counts for the nine-category pairs in Indonesia. The same script rebuilds both count files. |
| [named_economies.csv](data/named_economies.csv) | Named public-release economy codes, ISO codes, World Bank FY2027 income bands, and Anthropic’s published geographic regions. This is the fixed classification input. |
| [publisher_figure11.csv](data/publisher_figure11.csv) | The nine global counts and denominators behind Anthropic’s full-sample Figure 11. |

The **490,074-interview** publisher totals come from the chart’s published data. Public worldwide estimates are calculated independently from the public release. The two samples overlap, so this comparison is descriptive. The country and group estimates in this repository use the public release. [Anthropic Figure 11](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#change-figure) · [Publisher chart data](https://institute.anthropic.com/your-thoughts-on-ai/v/b505d1d1a61f/analysis/story-data.js)

## Verify from the raw release

The original Parquet snapshot used here had **273,181,505 bytes**, **187,098 rows**, and SHA-256:

```text
c6a4adeccad7c77bf381f6081ddfc36222e8c66aa836340e70b9acd4529a6e70
```

Download the December 10, 2026 version 1 Parquet file from Anthropic. The source’s download terms ask readers to avoid identifying or contacting participants. Anthropic may update the public file when participants ask for removal. If the snapshot has changed, build the updated counts into an output directory and inspect the differences. [Download and dataset license](https://institute.anthropic.com/your-thoughts-on-ai/download/)

```sh
python rebuild_inputs.py data/raw/transcripts.parquet
python rebuild_inputs.py data/raw/transcripts.parquet --output output/rebuilt
```

For the aggregate-to-results path, follow the [README setup](README.md#reproduce-the-results). The [notebook](notebooks/indonesia_ai_interviews.ipynb) imports the same rate and test functions used for its saved outputs. It exports the country rankings, benchmark rates, test results, and sensitivity checks to `output/`.
