import json
import subprocess
from pathlib import Path

from PIL import Image
from learning_project.cli import main


def test_lab08_console_formats(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    args = ['--report-dir', 'звіт/лабораторна']
    assert main(['lab08', 'init-report', *args]) == 0
    human = capsys.readouterr()
    assert human.out == f'status: passed\nsource_report: {Path(args[1])/"REPORT.md"}\n'
    assert main(['lab08', 'validate-report', *args]) == 1
    human = capsys.readouterr()
    assert main(['lab08', 'validate-report', *args, '--json']) == 1
    machine = capsys.readouterr()
    data = json.loads(machine.out)
    assert data['status'] == 'failed' and isinstance(data['checks'], list)
    assert human.out == (f"schema_version: {data['schema_version']}\nlab_id: lab08\nstatus: failed\nchecks:\n"
                         + json.dumps(data['checks'], indent=2, ensure_ascii=False) + '\n')
    assert human.err == machine.err == ''


def test_lab08_reporting_route(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    report = Path('reports/lab08')
    args = ['--report-dir', str(report)]
    assert main(['lab08', 'init-report', *args]) == 0
    source = report/'REPORT.md'
    original = source.read_bytes()
    assert main(['lab08', 'init-report', *args]) != 0
    assert source.read_bytes() == original
    assert main(['lab08', 'validate-report', *args]) != 0
    import re
    text = source.read_text(encoding='utf-8')
    text = '\n\n'.join(text.split('\n\n')[0:1]+text.split('\n\n')[2:])
    text = re.sub(r'^\[.*\]$', 'Відсутність модельних результатів задокументовано.', text, flags=re.M)
    text = text.replace('URL форка:', 'URL форка: https://github.com/test-student/course')
    text = text.replace('Особиста гілка:', 'Особиста гілка: lab08/test-student')
    text = text.replace('`complete` або `honest-partial`', '`honest-partial`')
    source.write_text(text, encoding='utf-8')
    for image in re.findall(r'\]\((screenshots/[^)]+)\)', text)[:-1]:
        Image.new('RGB', (12, 12)).save(report/image)
    assert main(['lab08', 'validate-report', *args]) == 0
    def git(*argv):
        return subprocess.check_output(['git', *argv], text=True).strip()
    git('init', '-q', '-b', 'lab08/test-student')
    git('add', 'reports')
    git('-c', 'user.name=Test Student', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'test report')
    head = git('rev-parse', 'HEAD')
    verify = ['lab08', 'verify', *args, '--final-commit', head]
    assert main(verify) == 0
    Image.new('RGB', (12, 12)).save(report/'screenshots/05-final-verification.png')
    assert main(['prepare-report', str(source)]) == 0
    output = (report/'submission/REPORT.md').read_text(encoding='utf-8')
    assert output.count('data:image/') == 5
    source.write_text(text+'\nChanged after commit.\n', encoding='utf-8')
    assert main(verify) != 0
