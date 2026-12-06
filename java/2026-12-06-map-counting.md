# 오늘의 학습 자료 · getOrDefault로 빈도 누적

map.getOrDefault(key, 0)은 키가 없을 때 0을 반환한다. 반환값에 1을 더해 put하면 첫 등장과 재등장을 같은 흐름으로 집계한다.

직접 만든 예제 [blue, red, blue]는 blue=2, red=1이다. Set은 두 종류만 보존하고 Map은 종류별 횟수를 보존한다.

핵심 질문. 키가 없을 때 get 결과를 바로 int로 받으면 어떤 문제가 생길까?

손풀이. [a, c, a, b, c, a]의 단계별 집계를 적고 최댓값을 고른다.

복습. Integer 언박싱, Set과 Map의 역할, 동률에서 답을 유지하는 조건을 확인한다.
