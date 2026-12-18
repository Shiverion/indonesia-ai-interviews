"""Reproduce the nine-domain comparison using aggregate interview counts."""

from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.oneway import anova_oneway
from statsmodels.stats.proportion import proportion_confint

from rebuild_inputs import DOMAINS


DATA = Path(__file__).resolve().parent / 'data'
LABELS = {key: label for key, (label, _) in DOMAINS.items()}
USE_LABELS = {'schoolwork': 'Studying for school', 'learning_research': 'Learning and research',
              'software_automation': 'Software and automation'}
INCOMES = {'Low income': 'Low', 'Lower middle income': 'Middle',
           'Upper middle income': 'Middle', 'High income': 'High'}
GROUPS = ['Low', 'Middle', 'High']


def read_data(name):
    # "NA" is the country code for Namibia.
    return pd.read_csv(DATA / f'{name}.csv', keep_default_na=False)


def load_inputs():
    counts = read_data('economy_tag_counts')
    economies = read_data('named_economies')
    classified = counts.merge(economies, on='country_code', validate='one_to_one')
    classified['income'] = classified.tier.map(INCOMES)
    return counts, classified


def eligible(economies, minimum=50):
    return economies.loc[economies.q6_tagged.ge(minimum)].copy()


def tidy_rates(economies, labels=None, denominator='interviews'):
    labels = LABELS if labels is None else labels
    metrics = economies.melt(
        id_vars=['country_code', 'country', 'tier', 'income', 'anthropic_region',
                 'interviews', 'q6_tagged', 'recent_tagged'],
        value_vars=list(labels), var_name='tag', value_name='hits',
    )
    metrics['metric'] = metrics.tag.map(labels)
    metrics['n'] = metrics[denominator]
    metrics['rate'] = 100 * metrics.hits / metrics.n
    low, high = proportion_confint(metrics.hits, metrics.n, method='wilson')
    metrics['ci_low'], metrics['ci_high'] = 100 * low, 100 * high
    return metrics


def benchmarks(rates):
    references = rates[rates.country_code.ne('ID')]
    grouped = references.groupby(['metric', 'income'], sort=False)
    result = grouped.agg(economies=('rate', 'size'), interviews=('interviews', 'sum'),
                         mean=('rate', 'mean'), sd=('rate', 'std')).reset_index()
    width = stats.t.ppf(.975, result.economies - 1) * result.sd / np.sqrt(result.economies)
    result['ci_low'], result['ci_high'] = result['mean'] - width, result['mean'] + width
    return result


def rank_economies(rates):
    ranked = rates.copy()
    ranked['global_rank'] = ranked.groupby('metric').rate.rank(ascending=False, method='min').astype('Int64')
    for name, cohort in {
        'middle_rank': ranked.income.eq('Middle'),
        'upper_middle_rank': ranked.tier.eq('Upper middle income'),
        'southeast_asia_rank': ranked.anthropic_region.eq('Southeast Asia'),
    }.items():
        ranks = ranked[cohort].groupby('metric').rate.rank(ascending=False, method='min')
        ranked[name] = ranks.astype('Int64')
    return ranked.sort_values(['tag', 'global_rank', 'country'])


def adjust(tests, *columns):
    for name in columns:
        tests[f'{name}_holm'] = np.nan
        valid = tests[name].notna()
        if valid.any():
            tests.loc[valid, f'{name}_holm'] = multipletests(tests.loc[valid, name], method='holm')[1]
    return tests


def unequal_variance_contrast(means, variances, dfs, coefficients):
    estimate = np.asarray(coefficients) @ means
    parts = np.square(coefficients) * variances
    se = np.sqrt(parts.sum())
    if se == 0:
        return estimate, np.nan, np.nan, np.nan
    df = parts.sum() ** 2 / (parts ** 2 / dfs).sum()
    width = stats.t.ppf(.975, df) * se
    return estimate, estimate - width, estimate + width, 2 * stats.t.sf(abs(estimate / se), df)


def hedges_g(first, second):
    df = len(first) + len(second) - 2
    pooled_var = ((len(first) - 1) * first.var(ddof=1) + (len(second) - 1) * second.var(ddof=1)) / df
    return (first.mean() - second.mean()) * (1 - 3 / (4 * df - 1)) / np.sqrt(pooled_var) if pooled_var > 0 else np.nan


def tests(rates):
    omnibus, pairs, indonesia = [], [], []
    for metric, frame in rates.groupby('metric', sort=False):
        reference = frame[frame.country_code.ne('ID')]
        groups = {group: reference.loc[reference.income.eq(group), 'rate'].to_numpy() for group in GROUPS}
        sizes = {f'{group.lower()}_n': len(sample) for group, sample in groups.items()}
        if min(sizes.values()) >= 3:
            samples = list(groups.values())
            test = anova_oneway(samples, use_var='unequal')
            means = [sample.mean() for sample in samples]
            variances = np.asarray([sample.var(ddof=1) / len(sample) for sample in samples])
            dfs = np.asarray([len(sample) - 1 for sample in samples])
            bend, lo, hi, p = unequal_variance_contrast(means, variances, dfs, [-.5, 1, -.5])
            omnibus.append({'metric': metric, **sizes, 'f': test.statistic, 'p': test.pvalue,
                            'rank_p': stats.kruskal(*samples).pvalue, 'middle_minus_endpoints': bend,
                            'bend_ci_low': lo, 'bend_ci_high': hi, 'bend_p': p})
        for lower, higher in combinations(GROUPS, 2):
            a, b = groups[higher], groups[lower]
            if min(len(a), len(b)) >= 3:
                test = stats.ttest_ind(a, b, equal_var=False)
                ci = test.confidence_interval()
                pairs.append({'metric': metric, 'comparison': f'{higher} minus {lower}',
                              'difference': a.mean() - b.mean(), 'ci_low': ci.low, 'ci_high': ci.high,
                              'hedges_g': hedges_g(a, b), 'p': test.pvalue})
        subject = frame[frame.country_code.eq('ID')].iloc[0]
        for group, sample in groups.items():
            if len(sample) >= 3:
                variance = subject.rate * (100 - subject.rate) / subject.n
                change, lo, hi, p = unequal_variance_contrast(
                    [subject.rate, sample.mean()], np.array([variance, sample.var(ddof=1) / len(sample)]),
                    [subject.n - 1, len(sample) - 1], [1, -1],
                )
                indonesia.append({'metric': metric, 'comparison': group, 'reference_n': len(sample),
                                  'difference': change, 'ci_low': lo, 'ci_high': hi, 'p': p})
    omnibus_columns = ['metric', 'low_n', 'middle_n', 'high_n', 'f', 'p', 'rank_p', 'middle_minus_endpoints',
                       'bend_ci_low', 'bend_ci_high', 'bend_p']
    return (
        adjust(pd.DataFrame(omnibus, columns=omnibus_columns), 'p', 'rank_p', 'bend_p'),
        adjust(pd.DataFrame(pairs), 'p'),
        adjust(pd.DataFrame(indonesia), 'p'),
    )


def paired_indonesia():
    paired = read_data('indonesia_paired_counts')
    paired['p'] = [
        stats.binomtest(row.first_only, row.first_only + row.second_only, .5).pvalue
        for row in paired.itertuples()
    ]
    paired['difference'] = 100 * (paired.first_only - paired.second_only) / paired.interviews
    return adjust(paired, 'p')


def compare_with_publisher(counts):
    full = read_data('publisher_figure11').set_index('metric').loc[list(LABELS.values())].reset_index()
    full['public_interviews'] = counts.interviews.sum()
    full['public_mentions'] = counts[list(LABELS)].sum().to_numpy()
    full['published_pct'] = 100 * full.published_mentions / full.published_interviews
    full['public_pct'] = 100 * full.public_mentions / full.public_interviews
    return full
