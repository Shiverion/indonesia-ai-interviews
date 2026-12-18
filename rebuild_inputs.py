"""Rebuild the country-level inputs from Anthropic's public Parquet file."""

from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path

import duckdb
import pandas as pd


DATA = Path(__file__).resolve().parent / 'data'
DOMAIN_LIST = "The part of life they'd like changed"
RECENT_LIST = 'What they used AI for'
DOMAINS = {
    'education': ('Education and learning', 'Education and learning'),
    'work': ('Work and the economy', 'Work and the economy'),
    'government': ('Government and politics', 'Government and politics'),
    'science': ('Science and technology', 'Science and technology'),
    'healthcare': ('Healthcare', 'Health care'),
    'thinking': ('Thinking and values', 'Thinking and values'),
    'justice': ('Justice and safety', 'Justice and safety'),
    'climate': ('Climate and infrastructure', 'Climate and infrastructure'),
    'culture': ('Culture and media', 'Culture and media'),
}
USES = {
    'schoolwork': 'Learning and research > Studying for school',
    'learning_research': 'Learning and research',
    'software_automation': 'Software and automation',
}


def extract(parquet):
    """Count one hit per interview per tag and retain only aggregate outputs."""
    with duckdb.connect(config={'threads': 4}) as db:
        db.execute("""
            CREATE TEMP TABLE tagged AS
            SELECT id, coalesce(nullif(country, ''), 'UNLOCATED') AS country_code,
                list_transform(list_filter(tags, tag -> tag.list = ?),
                    tag -> array_to_string(tag.path, ' > ')) AS domains,
                list_transform(list_filter(tags, tag -> tag.list = ?),
                    tag -> array_to_string(tag.path, ' > ')) AS recent
            FROM read_parquet(?)
        """, [DOMAIN_LIST, RECENT_LIST, str(parquet)])
        if not db.execute('SELECT count(*) = count(DISTINCT id) FROM tagged').fetchone()[0]:
            raise ValueError('Expected one row per non-null interview ID.')

        definitions = [(key, 'domains', path) for key, (_, path) in DOMAINS.items()]
        definitions.extend((key, 'recent', path) for key, path in USES.items())
        counts_sql = ', '.join(f'coalesce(count_if(list_contains({source}, ?)), 0)::BIGINT AS {key}'
                               for key, source, _ in definitions)
        totals = db.execute(f"""
            SELECT country_code, count(*) AS interviews,
                coalesce(count_if(len(domains) > 0), 0)::BIGINT AS q6_tagged,
                coalesce(count_if(len(recent) > 0), 0)::BIGINT AS recent_tagged,
                {counts_sql}
            FROM tagged GROUP BY country_code ORDER BY country_code
        """, [path for _, _, path in definitions]).df()

        flag_sql = ', '.join(f'coalesce(list_contains(domains, ?), false) AS {key}' for key in DOMAINS)
        flags = db.execute(f"SELECT {flag_sql} FROM tagged WHERE country_code = 'ID'",
                           [path for _, path in DOMAINS.values()]).df()
    pairs = pd.DataFrame([
        {'first': first, 'second': second, 'interviews': len(flags),
         'first_only': int((flags[first] & ~flags[second]).sum()),
         'second_only': int((flags[second] & ~flags[first]).sum())}
        for first, second in combinations(DOMAINS, 2)
    ])
    return {'economy_tag_counts': totals, 'indonesia_paired_counts': pairs}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('parquet', type=Path, help='Local copy of the public interview Parquet file')
    parser.add_argument('--output', type=Path, help='Write a new snapshot to this directory instead of comparing')
    args = parser.parse_args()
    for name, records in extract(args.parquet).items():
        if args.output:
            args.output.mkdir(parents=True, exist_ok=True)
            records.to_csv(args.output / f'{name}.csv', index=False)
        else:
            expected = pd.read_csv(DATA / f'{name}.csv', keep_default_na=False)
            pd.testing.assert_frame_equal(records, expected, check_dtype=False)
            print(f'{name}.csv matches all {len(records)} rows.')


if __name__ == '__main__':
    main()
