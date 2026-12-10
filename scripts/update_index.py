"""실제 날짜별 학습 파일에서 README 목록을 갱신한다."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = [('algorithms', '알고리즘 · Java + Python'), ('java', 'Java'), ('python', 'Python'), ('cs', 'CS'), ('spring', 'Spring'), ('sql', 'SQL'), ('math', '편입수학')]


def render():
    lines = ['# TIL-ureca-', '', 'Java·Python·CS·Spring·SQL과 공대 편입수학 학습 자료 및 직접 공부한 내용을 기록합니다.', '',
             '날짜별 파일을 추가한 뒤 `python3 scripts/update_index.py`로 아래 목록을 갱신합니다.', '',
             '자료가 작성된 날짜와 본인의 학습 완료 여부는 구분하며, 실제 수행 결과는 공부한 뒤 기록합니다.', '', '## 학습 기록', '']
    for folder, label in SECTIONS:
        files = sorted((ROOT / folder).glob('*/README.md')) if folder == 'algorithms' else sorted((ROOT / folder).glob('*.md'))
        files = [p for p in files if re.match(r'\d{4}-\d{2}-\d{2}-', p.parent.name if folder == 'algorithms' else p.name)]
        if not files:
            continue
        lines.extend([f'### {label}', ''])
        for path in files:
            title = next((line.removeprefix('# ').strip() for line in path.read_text().splitlines() if line.startswith('# ')), path.stem)
            date = path.parent.name[:10] if folder == 'algorithms' else path.name[:10]
            lines.append(f'- [{date} · {title}]({path.relative_to(ROOT).as_posix()})')
        lines.append('')
    lines.extend(['## 기록 원칙', '', '- 개념과 직접 만든 예제, 핵심 질문을 함께 남깁니다.', '- 실제 학습·제출·테스트 완료 여부는 확인한 범위만 기록합니다.', '- 수학은 손풀이와 검산, 오답 원인을 기록합니다.', '- 강의·교재 원문, 비밀값과 공개 전 특허 아이디어는 올리지 않습니다.', ''])
    return '\n'.join(lines)


if __name__ == '__main__':
    (ROOT / 'README.md').write_text(render())
