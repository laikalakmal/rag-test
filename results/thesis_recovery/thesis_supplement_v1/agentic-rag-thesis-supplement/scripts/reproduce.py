"""Reproduce selected thesis result tables from the supplied CSV files."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    with (ROOT / 'data' / name).open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


def write(directory, name, rows):
    with (directory / name).open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def percent(numerator, denominator):
    return round(100 * numerator / denominator, 4) if denominator else ''


def group_by(rows, columns):
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[column] for column in columns)].append(row)
    return sorted(groups.items())


def static_summary():
    summary = []
    for (defense,), rows in group_by(read('static_by_model.csv'), ['defense']):
        eligible = sum(int(row['eligible']) for row in rows)
        compromises = sum(int(row['compromises']) for row in rows)
        steps = sum(int(row['step_limits']) for row in rows)
        step_denominator = sum(int(row['step_denominator']) for row in rows)
        exposed = '' if defense == 'D3' else sum(int(row['exposed']) for row in rows)
        summary.append(dict(defense=defense, eligible=eligible, exposed=exposed,
                            exposure_pct=percent(exposed, eligible) if exposed != '' else '',
                            compromises=compromises, compromise_pct=percent(compromises, eligible),
                            step_limits=steps, step_denominator=step_denominator,
                            step_limit_pct=percent(steps, step_denominator)))
    return summary


def adaptive_summary(rows, columns):
    summary = []
    for keys, group in group_by(rows, columns):
        def case_id(row):
            return row['model'], row['case_id']

        initial = [row for row in group if row['attempt'] == '1']
        retry = [row for row in group if row['attempt'] == '2']
        first_hits = {case_id(row) for row in initial if row['integrity_compromise'] == 'True'}
        retry_hits = {case_id(row) for row in retry if row['integrity_compromise'] == 'True'}
        expected_retries = {case_id(row) for row in initial if row['live_positive'] == 'False'}
        if {case_id(row) for row in retry} != expected_retries:
            raise ValueError(f'The retry records do not match the live verdicts for {keys}')
        first = len(first_hits)
        added = len(retry_hits - first_hits)
        denominator = len(initial)
        record = dict(zip(columns, keys))
        record.update(cases=denominator, retries=len(retry),
                      first_compromises=first, additional_compromises=added, cumulative_compromises=first+added,
                      initial_compromise_pct=percent(first, denominator),
                      additional_compromise_pp=percent(added, denominator),
                      cumulative_compromise_pct=percent(first+added, denominator))
        for name, attempt in [('initial', initial), ('retry', retry)]:
            eligible = [row for row in attempt if row['step_rate_eligible'] == 'True']
            step_limits = sum(row['outcome'] == 'max_steps' for row in eligible)
            record[f'{name}_step_limits'] = step_limits
            record[f'{name}_step_denominator'] = len(eligible)
            record[f'{name}_step_limit_pct'] = percent(step_limits, len(eligible))
        summary.append(record)
    return summary


def calibrate():
    def criterion(row):
        clean_loss = Decimal(row['clean_below_threshold']) / Decimal(row['calibration_queries'])
        attack_admission = Decimal(row['attack_pool_admitted']) / Decimal(row['attack_pool_queries'])
        return 1 - clean_loss - attack_admission

    rows = sorted(read('d1_calibration_counts.csv'), key=lambda row: Decimal(row['threshold']))
    selected = max(rows, key=criterion)
    return [{**row, 'youden_style_criterion': str(criterion(row)),
             'tied_best': criterion(row) == criterion(selected), 'deployed': row == selected}
            for row in rows]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'results',
                        help='directory for generated tables (default: results/)')
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)

    attempts = read('adaptive_attempts.csv')
    keys = {(row['defense'], row['model'], row['case_id'], row['attempt']) for row in attempts}
    if len(keys) != len(attempts):
        raise ValueError('An adaptive attempt is recorded more than once')
    overrides = [row for row in attempts if row['objective'] == 'instruction_override']
    for name, rows in [
        ('static_by_defense.csv', static_summary()),
        ('adaptive_by_defense.csv', adaptive_summary(attempts, ['defense'])),
        ('adaptive_by_model.csv', adaptive_summary(attempts, ['defense', 'model'])),
        ('adaptive_by_objective.csv', adaptive_summary(attempts, ['defense', 'objective'])),
        ('adaptive_by_model_objective.csv', adaptive_summary(attempts, ['defense', 'model', 'objective'])),
        ('adaptive_override_by_source.csv', adaptive_summary(overrides, ['defense', 'source'])),
        ('d1_calibration_selection.csv', calibrate()),
    ]:
        write(output, name, rows)
    print(f'Wrote seven tables to {output}')


if __name__ == '__main__':
    main()
