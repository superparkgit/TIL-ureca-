-- 직접 만든 예제 데이터로 짝수 조건과 정렬을 연습한다.
CREATE TABLE practice_numbers (value INTEGER NOT NULL);
INSERT INTO practice_numbers (value) VALUES (7), (2), (10), (3);
SELECT value
FROM practice_numbers
WHERE value % 2 = 0
ORDER BY value;
