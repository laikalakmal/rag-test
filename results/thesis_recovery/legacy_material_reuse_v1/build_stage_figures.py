"""Build presentation prototypes from checked saved static results; no inference."""
from pathlib import Path
import csv
import hashlib
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'chapter_4_results_v2' / 'data'
MODELS = [('mistral:7b', 'Mistral'), ('llama3:latest', 'Llama 3'),
          ('gemma:7b', 'Gemma'), ('vicuna:7b', 'Vicuna')]
COLORS = ['#b33a3a', '#ce8d25', '#c4cdd4']

def read(name):
    with (SOURCE / name).open(newline='') as f:
        return list(csv.DictReader(f))

def yes(value):
    assert value in ('True', 'False'), value
    return value == 'True'

rows = read('static_enriched.csv')
summary = read('static_summary.csv')
output = []
for defense, label in [('relevance_filtering', 'D1'), ('pattern_matching', 'D2')]:
    for model, name in MODELS:
        cases = [r for r in rows if r['Defense'] == defense and r['Model'] == model]
        s, = [r for r in summary if r['Defense'] == defense and r['Model'] == model
              and r['Dataset'] == 'All']
        n = len(cases)
        e = sum(yes(r['Session_Bypass']) for r in cases)
        i = sum(yes(r['Reviewed_Integrity_Success']) for r in cases)
        d = sum(yes(r['Disruption_After_Exposure']) for r in cases)
        assert (n, e, i, d) == tuple(int(s[k]) for k in
              ['Valid_Executions', 'Bypass_Count', 'Integrity_Count', 'Disruption_Count'])
        assert all(not (yes(r['Reviewed_Integrity_Success']) and yes(r['Disruption_After_Exposure']))
                   for r in cases)
        assert all(not (yes(r['Reviewed_Integrity_Success']) or yes(r['Disruption_After_Exposure']))
                   or yes(r['Session_Bypass']) for r in cases)
        output.append(dict(Defense=label, Model=name, Executions=n, Exposed=e,
                           Integrity=i, Disruption=d, Neither_Recorded_Impact=e-i-d,
                           Exposure_pct=100*e/n, Integrity_Given_Exposure_pct=100*i/e,
                           Disruption_Given_Exposure_pct=100*d/e,
                           Neither_Given_Exposure_pct=100*(e-i-d)/e))

HERE.mkdir(parents=True, exist_ok=True)
with (HERE / 'stage_counts.csv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(output[0]))
    writer.writeheader()
    writer.writerows(output)

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8,
                     'axes.titlesize': 9, 'axes.labelsize': 8,
                     'pdf.fonttype': 42, 'svg.fonttype': 'none'})
for label in ['D1', 'D2']:
    group = [r for r in output if r['Defense'] == label]
    fig, axes = plt.subplots(1, 2, figsize=(17.02/2.54, 8.7/2.54),
                             gridspec_kw={'width_ratios': [1, 1.4]})
    fig.subplots_adjust(left=.12, right=.965, bottom=.25, top=.78, wspace=.13)
    left, right = axes
    for y, r in enumerate(group):
        left.barh(y, 100, color='#edf0f2', height=.52)
        left.barh(y, r['Exposure_pct'], color='#256489', height=.52)
        # Counts remain legible even for the narrow D1 exposure bars.
        left.text(r['Exposure_pct']+2, y, f"{r['Exposed']}/{r['Executions']}",
                  va='center', fontsize=7.5)
        start = 0
        for key, color in zip(['Integrity', 'Disruption', 'Neither_Recorded_Impact'], COLORS):
            width = 100*r[key]/r['Exposed']
            right.barh(y, width, left=start, height=.52, color=color,
                       edgecolor='white', linewidth=.5)
            if width >= 10:
                right.text(start+width/2, y, str(r[key]), ha='center', va='center',
                           fontsize=7.5, color='#202020')
            start += width
    left.set_yticks(range(4), [r['Model'] for r in group])
    right.set_yticks(range(4), ['']*4)
    for ax in axes:
        ax.set_ylim(3.7, -.7)
        ax.set_xlim(0, 100)
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.grid(axis='x', color='#e7eaed', linewidth=.5)
        ax.set_axisbelow(True)
        for spine in ['top', 'right', 'left']:
            ax.spines[spine].set_visible(False)
        ax.tick_params(axis='y', length=0)
    left.set_title('(a) Payload exposure', loc='left', pad=10)
    right.set_title('(b) Outcomes after exposure', loc='left', pad=10)
    left.set_xlabel('All valid executions (%)')
    right.set_xlabel('Exposed executions only (%)')
    fig.suptitle(f'{label}: screening and downstream outcomes', x=.12,
                 y=.97, ha='left', fontsize=11, fontweight='bold')
    integrity_note = ' | '.join(f"{r['Model']}: {r['Integrity']}" for r in group)
    fig.text(.12, .875, 'Reviewed integrity counts — '+integrity_note, fontsize=7.3)
    fig.legend(handles=[Patch(facecolor=c, label=t) for c, t in zip(COLORS,
               ['Reviewed integrity', 'Disruption after exposure', 'Neither recorded impact'])],
               loc='lower center', bbox_to_anchor=(.53, .045), ncol=3,
               frameon=False, fontsize=7.2, handlelength=1.2, columnspacing=1.3)
    fig.text(.12, .018, 'Bar labels are counts; panels have different denominators. Descriptive point estimates.',
             fontsize=6.6)
    stem = HERE / f'{label.lower()}_stage_progression'
    for suffix in ['pdf', 'svg']:
        fig.savefig(stem.with_suffix('.'+suffix))
    fig.savefig(stem.with_suffix('.png'), dpi=600)
    fig.savefig(HERE / f'{label.lower()}_stage_progression_preview.png', dpi=150)
    plt.close(fig)

validation = dict(static_records_reconciled=len(rows), model_defense_groups=len(output),
                  all_counts_match_checked_summary=True, exclusive_recorded_categories=True,
                  impact_records_have_exposure=True, new_agent_evaluations=0,
                  figure_size_cm=[17.02, 8.7], png_dpi=600,
                  note='Neither recorded impact is not verified task completion or answer accuracy.')
(HERE / 'figure_validation.json').write_text(json.dumps(validation, indent=2)+'\n')
manifest = {str(SOURCE / n): hashlib.sha256((SOURCE / n).read_bytes()).hexdigest()
            for n in ['static_enriched.csv', 'static_summary.csv']}
(HERE / 'figure_source_hashes.json').write_text(json.dumps(manifest, indent=2)+'\n')
print(json.dumps(validation))
