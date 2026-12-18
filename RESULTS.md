# Results

In Anthropic’s public interview sample, **307 of 2,781 interviews from Indonesia (11.04%)** included studying for school as a recent use. The equal-economy averages were **4.92%** in high-income economies, **8.73%** in middle-income economies, and **11.63%** in low-income economies. The broader software and automation category led recent use in Indonesia at **35.49%**, followed by learning and research at **34.45%**. [Reproducible notebook](notebooks/indonesia_ai_interviews.ipynb)

Education and learning had the largest observed share within Indonesia when people were asked what AI should help change. Work and the economy was nearly tied, 0.25 percentage points behind (paired Holm-adjusted p = .858). Indonesia also had the lowest observed shares for education, science and technology, and healthcare when compared with the three income-group averages.

## What people wanted AI to help change

Percentages are based on all public interviews in each economy. Values in parentheses are individual 95% confidence intervals. Each economy has equal weight within its income benchmark, with Indonesia held out. The global ranks in the next section use the same cohort of 121 named economies. [Methods](METHODS.md)

| Category | Indonesia (2,781 interviews) | High (50 economies, 114,310 interviews) | Middle (62 economies, 67,656 interviews) | Low (7 economies, 1,034 interviews) |
|---|---:|---:|---:|---:|
| Education and learning | 29.13% (27.47–30.84) | 31.20% (30.17–32.24) | 34.63% (33.47–35.79) | 39.81% (37.14–42.47) |
| Work and the economy | 28.87% (27.22–30.59) | 31.03% (30.02–32.04) | 26.80% (25.75–27.86) | 25.81% (23.03–28.59) |
| Government and politics | 26.75% (25.14–28.43) | 31.28% (29.92–32.64) | 24.80% (23.19–26.41) | 21.99% (18.06–25.91) |
| Science and technology | 14.64% (13.37–16.00) | 23.54% (22.43–24.66) | 19.68% (18.96–20.40) | 17.43% (12.57–22.29) |
| Healthcare | 13.30% (12.09–14.62) | 23.38% (22.47–24.29) | 20.47% (19.68–21.26) | 17.86% (13.97–21.75) |
| Thinking and values | 9.24% (8.22–10.37) | 11.13% (10.41–11.85) | 9.16% (8.44–9.88) | 9.97% (6.93–13.01) |
| Justice and safety | 3.88% (3.23–4.67) | 6.91% (6.52–7.30) | 6.08% (5.50–6.66) | 4.34% (2.36–6.33) |
| Climate and infrastructure | 3.09% (2.51–3.80) | 4.53% (4.05–5.02) | 3.29% (2.87–3.71) | 2.81% (0.86–4.75) |
| Culture and media | 2.45% (1.93–3.09) | 3.78% (3.36–4.20) | 2.66% (2.42–2.90) | 2.19% (0.81–3.56) |

## Indonesia’s ranks and the sample leaders

| Category | Indonesia global rank / 121 | Indonesia upper-middle rank / 34 | Highest observed economy |
|---|---:|---:|---|
| Education and learning | 101 | 26 | DR Congo 45.14% |
| Work and the economy | 53 | 13 | New Zealand 42.52% |
| Government and politics | 73 | 22 | Slovenia 39.85% |
| Science and technology | 117 | 34 | Denmark 31.29% |
| Healthcare | 117 | 33 | United Kingdom 30.14% |
| Thinking and values | 69 | 20 | Iceland 19.70% |
| Justice and safety | 109 | 32 | Ukraine 12.82% |
| Climate and infrastructure | 75 | 24 | Denmark 8.32% |
| Culture and media | 90 | 25 | Malta 10.17% |

Sample leaders can have wide intervals. Malta’s culture and media estimate comes from 59 interviews, with a 95% interval of 4.74–20.46%. The notebook exports all economy ranks, interview counts, and intervals. [Rank calculations](notebooks/indonesia_ai_interviews.ipynb)

## Statistically detectable differences

All nine income-group Welch tests passed Holm correction (adjusted p from .000023 to .01155). Education declined across the low-, middle-, and high-income averages. Seven categories increased, and thinking and values had a descriptive middle-income trough. None of the nine midpoint contrasts passed correction. In the pairwise tests, all three income groups differed for education. High income exceeded both other groups on work and government, and exceeded middle income on science, healthcare, thinking and values, climate, and culture. Justice and safety had a significant omnibus result and inconclusive corrected pairwise results.

The table shows every Indonesia gap that passed Holm correction, in **percentage points**. Parentheses show individual 95% confidence intervals. A dash marks an inconclusive comparison after correction.

| Category | Indonesia minus high | Indonesia minus middle | Indonesia minus low |
|---|---:|---:|---:|
| Education and learning | — | −5.51 (−7.55 to −3.47) | −10.68 (−13.63 to −7.74) |
| Government and politics | −4.53 (−6.65 to −2.40) | — | — |
| Science and technology | −8.91 (−10.62 to −7.19) | −5.05 (−6.54 to −3.55) | — |
| Healthcare | −10.08 (−11.63 to −8.53) | −7.16 (−8.65 to −5.68) | — |
| Justice and safety | −3.03 (−3.84 to −2.21) | −2.20 (−3.11 to −1.28) | — |
| Climate and infrastructure | −1.44 (−2.24 to −0.64) | — | — |
| Culture and media | −1.34 (−2.04 to −0.63) | — | — |

Work and the economy and thinking and values were inconclusive against all three benchmarks. The small low-income comparison is based entirely on economies in Sub-Saharan Africa. At the 200-tag cutoff, Indonesia ranked last for science and technology and for healthcare among 80 eligible economies. [Full tests and sensitivity checks](notebooks/indonesia_ai_interviews.ipynb)

## Public release and Anthropic’s Figure 11

Anthropic’s full-sample chart covers **490,074 interviews**. In its chart, education, work, and government are the three leading categories globally, at 29.14%, 29.00%, and 27.21%. The **187,098 public interviews** have the same three leaders, at 31.34%, 30.83%, and 30.49%. Healthcare narrowly leads science and technology in the public data, reversing their order in the published full-sample chart. The notebook shows the exact counts and rates for all nine. [Anthropic Figure 11](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#change-figure) · [Full-sample counts](data/publisher_figure11.csv)

The results show which subjects surfaced in an opt-in interview sample. A topic’s interview share can reflect what people chose to discuss, how questions were asked, and which tags were applied. The aggregate comparison leaves open how much the people who mentioned schoolwork and those who named education as a priority overlap. [Methods and interpretation](METHODS.md)
