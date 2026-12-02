---
name: ps-new-problem
description: PS 알고리즘 문제풀이 레포에서 BOJ·프로그래머스·LeetCode·Codeforces 문제의 day_XX/{judge}_{id}/ 폴더와 언어별 보일러플레이트를 만든다(BOJ·프로그래머스·LeetCode 는 Java/C++/Python, 프로그래머스 SQL 문제는 `.sql` 하나, Codeforces 는 C++). 새 달의 첫 실행이면 월 모듈(.iml)도 함께 만든다. 인자 없이 호출되면 현재 Chrome에 열려있는 문제 탭들을 자동으로 스캔해서 한번에 세팅한다. "새 문제 만들어줘", "문제 세팅해줘", "스캐폴드해줘" 같은 요청, 또는 특정 문제로 템플릿 요청 시 사용.
---

# PS 문제 스캐폴딩 (BOJ · 프로그래머스 · LeetCode · Codeforces)

문제 탐지, day_XX 결정, 시작 코드 fetch, 파일 생성, 월 모듈 세팅을 `new-problem.py`가 전부 처리한다.

## 실행

```
<이 스킬의 base directory>/new-problem.py [문제 ...]
```

- **인자 없이 호출**(기본): 열려 있는 Chrome 탭에서 아래 4개 저지의 문제 URL을 전부 추출해 한 번에 처리한다. 다른 사이트 탭은 무시.
- **특정 문제를 인자로 줄 때**: 다음 중 아무 형태나 (여러 개면 공백 구분)
  - 문제 URL 그대로 (`https://leetcode.com/problems/two-sum/`)
  - BOJ = URL 이나 `boj:1000` (숫자만 주면 프로그래머스로 읽히므로 접두사가 필요하다)
  - 프로그래머스 = 숫자 (`42578`), LeetCode = slug (`two-sum`), Codeforces = `2148A` (대소문자 아무거나)
  - 모호하면 접두사: `boj:1000` `prms:42578` `leet:two-sum` `cofo:2148A`
- day_XX 번호 = **실행 시각의 '일'**(`date.today().day`, zero-pad). 같은 날 재실행하면 같은 `day_XX`에 누적된다. Claude가 계산하지 않는다.
- 이미 있는 `{judge}_{id}/` 폴더는 건너뛴다(skipped 보고). **오늘 day_XX 안에서만** 검사하므로 예전 day의 같은 문제도 다시 만들 수 있다.
- **git add/commit은 하지 않는다** — 스캐폴딩만. 풀이 커밋은 블로그 레포 담당(`PS/CLAUDE.md` 작업 범위 참조).

## 월 모듈

- 이번 달 `{year}-{month}/{year}-{month}.iml` 이 없으면 만들고 `.idea/modules.xml` 에 등록한다. `.idea/` 는 gitignore 대상이라 등록은 로컬에만 남는다.
- 새로 만들면 `module:` 줄이 출력된다. `.iml` 이 커밋 전임을 알리고, 커밋 지시를 받으면 그 파일 하나만 `chore: {year}-{month} 모듈 세팅` 으로 커밋한다.

## 저지별 동작

| 저지         | URL 패턴                                                                                       | 폴더                     | 파일         | 시작 코드                                                                        |
| ------------ | ---------------------------------------------------------------------------------------------- | ------------------------ | ------------ | -------------------------------------------------------------------------------- |
| BOJ          | `acmicpc.net/problem/{n}`                                                                      | `boj_{n}`                | `Main.*`     | Java·C++·Python 고정 보일러플레이트 (네트워크 안 씀)                             |
| 프로그래머스 | `school.programmers.co.kr/learn/courses/30/lessons/{id}`                                       | `prms_{id}`              | `Solution.*` | 공식 스켈레톤 fetch (언어별)                                                     |
| LeetCode     | `leetcode.com/problems/{slug}`                                                                 | `leet_{frontendId}`      | `Solution.*` | 공식 GraphQL `codeSnippets` fetch (로그인 불필요, **프리미엄 문제는 실패 처리**) |
| Codeforces   | `codeforces.com/(contest\|gym)/{c}/problem/{x}`<br>`codeforces.com/problemset/problem/{c}/{x}` | `cofo_{c}{x}` (x 소문자) | `Main.cpp`   | **C++ 만** 생성. 시작 코드 개념이 없어 고정 보일러플레이트 (네트워크 안 씀)      |

### 생성되는 파일 상세

- **BOJ**: `Main.java`(`package` + `import java.io.*;` + `br` 선언, `throws IOException`), `Main.cpp`(`bits/stdc++.h` + 입출력 동기화 해제 `main`), `Main.py`(`import sys` + `input = sys.stdin.readline`). CONVENTIONS 5.1·6.1·7장 템플릿이고 쓰는 import 만 두므로 `java.util` 은 필요할 때 추가한다. Python 은 최상위에 바로 쓰고 `main()` 으로 감싸지 않으므로(CONVENTIONS 7장) 두 줄만 둔다. 문제 이름은 조회하지 않는다.
- **프로그래머스**: Java엔 `package day_XX.prms_{id};`, cpp는 `#include`/`using` 줄을 `bits/stdc++.h` 고정 헤더로 교체. 표준입출력(`main`) 스타일 문제면 cpp `main()` 동기화 해제 + py `input = sys.stdin.readline`을 덧붙인다.
- **프로그래머스 SQL**: 문제 페이지 언어 목록에 `mysql` 이 있으면 SQL 문제로 보고 `Solution.sql` 하나만 만든다(Java/C++/Python 안 만듦). 내용은 페이지가 주는 기본 템플릿 그대로 — 구형은 `-- 코드를 입력하세요\nSELECT`, 신형은 `-- 코드를 작성해주세요` 만. 판별은 `?language=mysql` 요청 1회로 하고, 일반 문제면 기존 3언어 흐름으로 넘어간다. SQL 은 감사·`CONVENTIONS.md` 대상이 아니다(그때그때 점검). 언어 목록을 안 가르면 java/cpp/python3 어느 쪽으로 받아도 SQL 템플릿이 내려와 `prms_lang_ok` 가 python 을 오통과시켜 `Solution.py` 에 SQL 이 들어간다.
- **LeetCode**: 저지가 주는 클래스 그대로(대개 `class Solution`, design 문제는 `MyCircularQueue` 등 문제별 클래스). Java는 `package` + (시그니처가 `java.util` 타입을 참조하면) `import java.util.*;`, cpp는 `bits/stdc++.h` 헤더 프리펜드, py는 스니펫을 그대로(LeetCode 가 이미 `list[int]`·`TreeNode | None` 표기를 줘서 typing import 불필요).
- **Codeforces**: `Main.cpp` 하나만 — `#include <bits/stdc++.h>` + 빈 `void solve()` + `int main()`(`ios::sync_with_stdio(0); cin.tie(0);` 후 `int t; cin >> t; while (t--) solve();`). 멀티테스트가 기본형이라 `CONVENTIONS.md` 5.1·1.5 와 같고, 단일 테스트 문제면 `t` 루프만 지운다. (Java/Python 은 안 만든다 — 사용자 방침)
- CRLF는 LF로 정규화한다. 로그인 없이 받는 기본 스켈레톤이라 항상 깨끗하게 생성된다.

## 실패 시

- 지원 저지 탭이 하나도 없으면(또는 인자 파싱 실패) 에러 메시지 그대로 보고.
- 특정 문제 fetch 실패(네트워크, 없는 slug/번호, LeetCode 프리미엄)는 그 문제만 `failed`로 보고하고 나머지는 정상 처리. 재시도 없음.
- 종료 코드는 **전부 실패했을 때만** 1, 일부라도 생성되면 0 — 성공/실패는 stdout `created:` / stderr `failed:` 목록으로 판단.
- day_XX 디렉터리와 월 모듈은 하나라도 생성에 성공했을 때만 만들어진다(전부 실패하거나 건너뛰면 빈 폴더가 안 남음).
