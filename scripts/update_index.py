"""실제 날짜별 학습 파일에서 README 목록을 갱신한다."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = [('algorithms', '알고리즘 · Java + Python'), ('java', 'Java'), ('python', 'Python'), ('cs', 'CS'), ('spring', 'Spring'), ('sql', 'SQL'), ('math', '편입수학'), ('reviews', '주간·월간 복습')]


def render():
    lines = ['# TIL-ureca-', '', 'Java·Python·CS·Spring·SQL과 공대 편입수학 학습 자료 및 직접 공부한 내용을 기록합니다.', '',
             '날짜별 파일을 추가한 뒤 `python3 scripts/update_index.py`로 아래 목록을 갱신합니다.', '',
             '자료가 작성된 날짜와 본인의 학습 완료 여부는 구분하며, 실제 수행 결과는 공부한 뒤 기록합니다.', '', '## 학습 기록', '']
    for folder, label in SECTIONS:
        files = sorted((ROOT / folder).glob('*/README.md')) if folder == 'algorithms' else sorted((ROOT / folder).glob('*.md'))
        files = [p for p in files if folder == 'reviews' or re.match(r'\d{4}-\d{2}-\d{2}-', p.parent.name if folder == 'algorithms' else p.name)]
        if not files:
            continue
        lines.extend([f'### {label}', ''])
        for path in files:
            title = next((line.removeprefix('# ').strip() for line in path.read_text().splitlines() if line.startswith('# ')), path.stem)
            date = (path.stem.split('-', 1)[1] if folder == 'reviews' else path.parent.name[:10] if folder == 'algorithms' else path.name[:10])
            lines.append(f'- [{date} · {title}]({path.relative_to(ROOT).as_posix()})')
        lines.append('')
    lines.extend(['## 기록 원칙', '', '- 개념과 직접 만든 예제, 핵심 질문을 함께 남깁니다.', '- 실제 학습·제출·테스트 완료 여부는 확인한 범위만 기록합니다.', '- 수학은 손풀이와 검산, 오답 원인을 기록합니다.', '- 강의·교재 원문, 비밀값과 공개 전 특허 아이디어는 올리지 않습니다.', ''])
    return '\n'.join(lines).replace('## 학습 기록', '## 학습·복습 일정 · 한국 시간 오전 7시\n\n| 날짜 | 자료와 학습 범위 |\n|---|---|\n| 월~토 | algo의 새 문제 3개에 대한 Java·Python AI 참고 자료와 CS·Java·Spring·편입수학 학습 자료 |\n| 일요일 | 그 주 월~토 문제·TIL의 핵심 개념, 문법, 오답과 손풀이 복습 |\n| 매월 마지막 날 | 그달 전체 문제·TIL 총복습과 다음 달 복습 항목 정리 |\n\n- **월말 전체 복습을 최우선**으로 합니다. 그 외 일요일은 주간 복습, 그 외 월~토는 신규 학습일입니다.\n- 복습일에는 새 문제·새 진도를 추가하지 않습니다. 월말이 일요일이면 월간 복습에 해당 주도 함께 포함합니다.\n- 알고리즘 공동 스터디는 서희와 재민이 Java·Python으로 각각 직접 풀고 질문·오답을 공유합니다. TIL의 AI 참고 코드는 직접 풀이 후 확인하며 수행 완료로 집계하지 않습니다.\n- 복습 자료는 `reviews/`에 주간·월간으로 작성하고 README 색인에 연결합니다. 실제 재풀이·읽기·손풀이 완료 여부는 별도로 기록합니다.\n- SQL은 선택 과목이며, 수학은 완료 보고와 확인 가능한 진도에 맞춰 진행합니다.\n\n' + '## 학습 기록', 1)


if __name__ == '__main__':
    (ROOT / 'README.md').write_text(render())
