#!/usr/bin/env python3
"""Check catalog structure and isolated copies. This does not run a skill harness."""
from pathlib import Path
import re
import shutil
import sys
import tempfile
from urllib.parse import unquote, urlsplit

if sys.flags.optimize:
    raise SystemExit('Run without Python optimization so checks execute')
ROOT = Path(__file__).resolve().parents[1]
receivers = {'orchestrate': ['conduct', 'lead'], 'conduct': ['lead'], 'lead': []}
coord = set(receivers)
session_titles = {
    'orchestrate': 'Orchestrator · <area>',
    'conduct': 'Conductor · <epic ID> · <epic name>',
    'lead': 'Lead · <epic ID> · <task name>',
}
other = {'dissect', 'consult', 'panel', 'revolver', 'drill', 'debloat', 'despaghettify'}
automatic = coord | {'consult'}
expected = coord | other
skills = ROOT / 'skills'
assert {p.name for p in skills.iterdir() if p.is_dir()} == expected, 'skill inventory'
readme = (ROOT / 'README.md').read_text()
license_bytes = (ROOT / 'LICENSE').read_bytes()
for dest in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', readme):
    url = urlsplit(dest)
    if not url.scheme and not url.netloc and url.path:
        assert (ROOT / unquote(url.path)).exists(), f'broken README link: {dest}'
for name in sorted(expected):
    folder = skills / name
    payload = (folder / 'SKILL.md').read_text()
    front = payload.split('---', 2)[1]
    assert re.search(r'^name: ' + name + r'$', front, re.M), name
    description = next(line.removeprefix('description: ') for line in front.splitlines()
                       if line.startswith('description: '))
    # consult's description carries its consent safeguard, so it may run longer.
    assert 0 < len(description) <= (180 if name == 'consult' else 96), name
    if name == 'consult':
        assert 'Called by the user, settles the question' in description, name
        assert 'A verdict is not permission.' in payload, name
        assert 'Never stands in for permission' in description, name
    assert not description.startswith('Manual only.'), name
    assert 'Use only when' not in payload.split('---', 2)[2].strip().split('\n\n')[1], name
    assert ('disable-model-invocation: true' in front) == (name not in automatic), name
    assert (folder / 'LICENSE').read_bytes() == license_bytes, f'{name}: license notice'
    meta = (folder / 'agents/openai.yaml').read_text()
    value = 'true' if name in automatic else 'false'
    assert meta.strip() == f'policy:\n  allow_implicit_invocation: {value}', f'{name}: policy layout'
    assert f'skills/{name}/SKILL.md' in readme, name
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / name
        shutil.copytree(folder, target)
        assert (target / 'SKILL.md').read_text() == payload
        assert (target / 'agents/openai.yaml').read_text() == meta
        assert (target / 'LICENSE').read_bytes() == license_bytes
        if name in coord:
            rules = ' '.join(payload.split())
            assert f'`{session_titles[name]}` at startup' in rules, name
            if '<epic ID>' in session_titles[name]:
                assert "Omit the ID and its separator if unknown or already visible in an ancestor's title" in rules, name
            if receivers[name]:
                assert "check each direct child's session title" in rules, name
                assert 'even when omitted from the title' in rules, name
            if name == 'lead':
                assert 'replace only the task name with `#<number>: <exact PR title>`' in rules, name
                assert 'every PR rename' in rules, name
            assert 'Assignment brief' in description and re.search(rf'\b{name}\b', description), name
            blocks = re.findall(r'^### Assignment brief\n\n((?:>[^\n]*\n)+)', payload, re.M)
            assert len(blocks) == payload.splitlines().count('### Assignment brief'), name
            actual = [re.findall(r'load and follow `([a-z-]+)`', block) for block in blocks]
            assert sorted(actual) == [[target] for target in receivers[name]], (name, actual)
            assert all('unavailable' in block and 'stop' in block.lower() for block in blocks), name
            assert 'native picker' in payload.lower() and 'silence' in payload.lower(), name
            assert "Never select the host's top" in ' '.join(payload.split()), name
            assert 'never one flat choice' in ' '.join(payload.split()), name
            assert 'exactly one tier below frontier' not in ' '.join(payload.split()), name
            assert not re.search(r'\b(?:Delegators?|Workers?|Coders?|Performers?|Producers?)\b|`(?:work|delegate|perform|produce)`', payload), name
            assert all('two-way communication' in block and 'direct your own' in block
                       and 'chosen arrangement and scope' in block
                       for block in blocks), name
            for rule in ('A subagent or a standalone session can own a role',
                         'two-way communication', 'required nesting depth',
                         'If several options qualify', 'native picker before launch',
                         'pass it down in each brief', 'If only one option qualifies',
                         'launch, direct, monitor and follow up'):
                assert rule in ' '.join(payload.split()), (name, rule)
            assert 'standalone session link' not in payload and 'reopenable standalone' not in payload, name
            assert 'Archive only with explicit consent' in payload, name
            assert 'Close a finished Lead without asking.' in payload, name
            assert 'Everything else needs consent' in rules, name
            assert 'An advisor only advises.' in ' '.join(payload.split()), name
            assert 'Never promote' in payload, name
            for old_rule in ('At each agreed checkpoint', 'check every unfinished direct assignment',
                             'Check back by [deadline]', 'immediately relay changes to timing'):
                assert old_rule not in rules, (name, old_rule)
            assert 'Do not acknowledge informational messages.' in rules, name
            assert 'inspect only the affected assignment' in rules, name
            if receivers[name]:
                assert all('No routine check-ins.' in block for block in blocks), name
                assert 'Never run validations yourself' in rules, name
            else:
                assert 'No routine check-ins.' in rules, name
            for rule in ('Carry rules down word for word.', 'Report from the record.',
                         'copied word for word with their source'):
                assert rule in rules, (name, rule)
            if name in {'conduct', 'orchestrate'}:
                assert 'One Lead, one change.' in rules.split('## 1.', 1)[0], name
                assert 'Never hand it to a finished or busy session instead.' in rules, name
                assert 'Split by dependency, not size.' in rules, name
                assert all('copied word for word with their source' in ' '.join(block.replace('>', ' ').split())
                           for block in blocks), name
            if name in {'conduct', 'orchestrate'}:
                assert '### Keep work moving' in payload, name
                flat = ' '.join(payload.split())
                assert 'finishes its stance cycle before publishing' in flat, name
                assert 'recorded per-stance reassessment and scoped re-runs are the review' in flat, name
                assert 'Request another review only for a changed target' not in flat, (name, 'parent forces full re-review')
                assert 'verify it resumed' in ' '.join(payload.split()), name
            if name == 'lead':
                assert 'Reply that it needs a fresh Lead' in rules, name
                assert '\n# Lead\n' in payload, name
                # Stance review precedes publication and is read before step 1.
                preamble = ' '.join(payload.split('## 1. Understand', 1)[0].split())
                order = ['Implement and inspect', 'Run the stance cycle on the committed, unpublished head',
                         'Publish, such as by pushing or opening the PR, only once that cycle is finished',
                         "Then follow the repository's own review, CI and delivery"]
                assert all(step in preamble for step in order), 'review-before-publish order'
                assert [preamble.index(step) for step in order] == sorted(preamble.index(step) for step in order)
                for rule in ("Never post stance findings through the repository's review channel",
                             "never replaces or completes the stance cycle"):
                    assert rule in preamble, rule
                assert 'publication or recording order before repairs' not in payload, name
                assert 'repeat independent review' not in ' '.join(payload.split()), 'lead restarts review on every range change'
                flat = ' '.join(payload.split())
                for rule in ('Never use your own tier or higher for authoring or review',
                             'Step up one tier only after a failure caused by capability',
                             'an implementation subagent makes it',
                             "check the author's account of every removed case",
                             'for each removed or rewritten test case',
                             'Remove the scratch folders'):
                    assert rule in flat, rule
                assert 'model exactly one tier below your verified runtime' not in flat, 'authors pinned one tier below the Lead'
                assert "run the cycle's scoped re-runs for its diff, not a fresh full cycle" in preamble, 'post-publication repair path'
                steps = re.findall(r'^## (\d+)\. (.+)$', payload, re.M)
                phases = 'Understand Design Implement Inspect Review Validate Deliver'.split()
                assert steps == [(str(i), phase) for i, phase in enumerate(phases, 1)], steps
                inspection = payload.split('## 4. Inspect', 1)[1].split('## 5. Review', 1)[0]
                for rule in ('hidden failures', 'suppressed tests', 'out-of-scope edits',
                             'Preserve unrelated work', 'authorization before directing a revert'):
                    assert rule in ' '.join(inspection.split()), rule
                validation = payload.split('## 6. Validate', 1)[1].split('## 7. Deliver', 1)[0]
                for rule in ('both automated coverage and manual testing',
                             'manually exercise the changed behavior',
                             'even when no human inspection is requested',
                             'until both checks pass'):
                    assert rule in ' '.join(validation.split()), rule
        assert not re.search(r'load (?:and follow )?(?:orchestrate|conduct|lead|produce|perform|delegate|work|delivery-\w+)', payload, re.I)
# Both skills ship independently. Keep the complete cycle in each copy.
def review_cycle(name):
    body = (skills / name / 'SKILL.md').read_text()
    return body.split('### Review cycle', 1)[1].strip().split('\n\n', 1)[0]

cycle = review_cycle('lead')
assert cycle == review_cycle('revolver'), 'review rules diverged'
for rule in ('start with three', 'strictly sequentially', 'fresh independent',
             'cheapest that is adequate', 'every stance once before repeating any',
             'concrete breakage can decide', 'once as a sweep, not as a stance',
             'pre-existing', 'Without evidence for another class, a finding is blocking',
             '`touched: <path or property>` or `untouched`', 'Scope the re-run to the repair diff',
             'Count the consumers of each changed symbol', 'every change after its latest run',
             'keep the clean result of every untouched stance', 'neither class blocks completion',
             'A repair round is one batched repair', 'after three rounds',
             'a decision with options and a recommendation',
             'Before reading any reviewer report', 'observable failure',
             'whether the check observes', 'Reproduce blockers',
             'Scale stances with size and risk', 'needs one, or none where the project',
             "chosen for that stance's difficulty", "Never select the host's top tier",
             'below your own tier', 'the probes you chose', 'Name one scratch folder'):
    for name in ('lead', 'revolver'):
        assert rule.lower() in ' '.join(review_cycle(name).split()).lower(), (name, rule)
# Guard against the restart loop: a repair must not reset every stance.
assert not re.search(r'restart from the first stance|no cycle limit|full cycle in which every stance',
                     ' '.join(cycle.split()), re.I), 'review cycle restarts after every repair'

for path in [*skills.rglob('*.md'), *skills.rglob('*.yaml'), ROOT / 'README.md', ROOT / 'AGENTS.md', ROOT / 'docs/decisions/0001-workflow-catalog.md', ROOT / 'evals/coordination.md']:
    text = path.read_text()
    assert not re.search(r'delivery-(?:coder|worker|lead|manager)', text, re.I), path
    assert not re.search(r'\b(?:gpt-[\w.\-]+|Astra|Sol|Terra|Luna|Fable)\b', text, re.I), path
    assert '/Volumes/' not in text and '/Users/' not in text, path
for group in ('Coordination', 'Reasoning', 'Review', 'Design and improvement'):
    assert group in readme
print(f'PASS: {len(expected)} skills, metadata, links, isolation copies and active-content constraints')
