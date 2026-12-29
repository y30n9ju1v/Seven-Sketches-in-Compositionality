# 합성성의 일곱 스케치 (Seven Sketches in Compositionality) — 한국어 완역본

원서: *Seven Sketches in Compositionality: An Invitation to Applied Category Theory*  
저자: Brendan Fong, David I. Spivak (`arXiv:1803.05316`)  
라이선스: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (한국어 완역 및 도식 발췌 출처 표기)

## 챕터 구성

- `index.adoc` — 전체 도서 엔트리포인트
- `00-preface.adoc` — 서문
- `01-cascade-effects.adoc` — 1장. 생성적 효과: 순서와 갈루아 연결
- `02-resource-theory.adoc` — 2장. 자원 이론: 모노이달 선순서와 풍부화
- `03-data-transformations.adoc` — 3장. 데이터베이스: 범주, 함자, 그리고 (여)극한
- `04-collaborative-design.adoc` — 4장. 협업 설계: 프로함자와 모노이달 범주
- `05-signal-flow-graphs.adoc` — 5장. 신호 흐름 그래프: 프롭, 표시, 그리고 증명
- `06-electric-circuits.adoc` — 6장. 전기 회로: 하이퍼그래프 범주와 오퍼래드
- `07-logic-of-behavior.adoc` — 7장. 행동의 논리: 층, 토포스, 언어
- `08-solutions.adoc` — 부록 A. 연습문제 풀이
- `09-bibliography.adoc` — 원서 참고문헌 93건 (문헌 제목·저자명 원문 유지)
- `10-index.adoc` — 원문 대조용 영문 색인 (원서 쪽수이며 번역본 쪽수가 아님)
- `figures/` — 원서 PDF(`arXiv:1803.05316`, CC BY 4.0)에서 추출한 도식 이미지 및 매니페스트

## 교정 기준

본문의 정의·예제·연습문제 번호와 풀이 242건의 번호는 함께 보관한 원서 PDF에 맞췄습니다.
풀이에는 대응하는 본문 문제 번호를 표시했습니다. AsciiDoc 원고의 내부 링크는
현재 PDF 변환기에서 일반 텍스트로 표시됩니다. 원서의 절 계층을 유지하며,
원문의 문단 수준 제목은 절 번호를 추가하지 않는 소제목으로 표시합니다.
그림 재추출 좌표와 원문 PDF 페이지는 `figures/recrop_manifest.json`에 기록합니다.

번호·이미지 참조·참고문헌 및 PDF의 잔여 마크업 검사는 저장소 루트에서 실행합니다.

```sh
python3 books/seven_sketches_in_compositionality/scripts/verify_translation.py --pdf output/pdf/seven_sketches_in_compositionality/book.pdf
```

이 검사는 구조와 렌더링 검증이며, 모든 문장의 번역 정확성을 보증하지는 않습니다.
