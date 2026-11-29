# 오늘의 학습 자료 · 정렬 기준 연결

Comparator.comparingInt(String::length)는 길이를 비교한다. thenComparing(Comparator.naturalOrder())을 연결하면 길이가 같을 때 문자열 자연 순서를 적용한다.

직접 만든 예제 ["bee", "a", "ant"]는 ["a", "ant", "bee"]가 된다.

핵심 질문. 두 비교 기준의 순서를 뒤집으면 결과가 어떻게 달라질까?

손풀이. ["z", "ab", "aa", "b"]를 길이 우선과 사전순 우선으로 각각 정렬한다.

복습. equals의 내용 비교, 정렬 후 중복이 이웃하는 이유, 첫 원소 처리를 확인한다.
