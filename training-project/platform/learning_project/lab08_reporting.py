"""Report preparation checks, not grading or rerunning model calls."""
import re
from pathlib import Path

from .lab04 import _write_new_output
from .report_contract import validate_report_contract, verify_report_contract
from .workflow import WorkflowError

HEADINGS = ('Ідентифікація', 'Мета роботи', 'Хід виконання', 'Висновки')
SCREENSHOTS = ('01-read-only-attempt.png', '02-request-inspection.png',
               '03-graph-recovery.png', '04-controlled-stop.png', '05-final-verification.png')
EVIDENCE = ('first-read/trace.json', 'adaptive/run-metadata.json',
            'recovery/restored-collection/accepted.json', 'recovery/graph.json',
            'recovery/paths-1.json', 'stop-check/summary.json',
            'stop-check/interrupted/decision-1/request.json',
            'stop-check/interrupted/decision-1/provider-response.json',
            'stop-check/interrupted/run-metadata.json')


def init_report(report_dir: Path) -> dict:
    screenshots = report_dir/'screenshots'
    if screenshots.is_symlink() or (screenshots.exists() and not screenshots.is_dir()):
        raise WorkflowError('The screenshot directory must be a local directory.')
    fixture = Path(__file__).resolve().parents[2]/'fixtures/lab08/REPORT.md'
    _write_new_output(report_dir/'REPORT.md', fixture.read_text(encoding='utf-8'))
    screenshots.mkdir(exist_ok=True)
    return {'status': 'passed', 'source_report': str(report_dir/'REPORT.md')}


def validate_report(report_dir: Path) -> dict:
    report = report_dir/'REPORT.md'
    text = report.read_text(encoding='utf-8') if report.is_file() else ''
    states = re.findall(r'^[ \t]*(?:[-*][ \t]*)?Статус завершення:[ \t]*`?(complete|honest-partial)`?[ \t]*$', text, re.M)
    complete = states == ['complete']
    result = validate_report_contract(
        report_dir=report_dir, lab_id='lab08', lab_label='Laboratory 08', headings=HEADINGS,
        screenshots=SCREENSHOTS, required_evidence=EVIDENCE if complete else (),
        internal_stage_pattern=r'\b(?:Authoring\s+(?:Stage|Gate)|Stage\s+[A-E])\b',
        evidence_present_message='required evidence inventory checked for the recorded completion state',
        personal_branch_pattern=r'lab08/[A-Za-z0-9._-]+', personal_branch_example='lab08/<student-id>')
    filled = not re.search(r'^\[[^\n]+\]\s*$', text, re.M) and 'Заповнити звіт українською мовою' not in text
    result['checks'].append({'check_id': 'report-prompts', 'status': 'passed' if filled else 'failed',
                             'message': 'replace template instructions and prompts'})
    result['checks'].append({'check_id': 'report-state', 'status': 'passed' if len(states) == 1 else 'failed',
                             'message': 'record exactly one completion state'})
    if not filled or len(states) != 1:
        result['status'] = 'failed'
    return result


def verify(report_dir: Path, final_commit: str) -> dict:
    return verify_report_contract(
        report_dir=report_dir, final_commit=final_commit, lab_id='lab08', lab_label='Laboratory 08',
        screenshots=SCREENSHOTS, validation=validate_report(report_dir))
