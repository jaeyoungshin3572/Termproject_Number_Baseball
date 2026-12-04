# 힌트 기능이 포함된 3자리 숫자야구 (Number Baseball)

## 1. 프로젝트 개요
터미널(Git Bash)에서 실행하는 3자리 숫자야구 게임입니다.
컴퓨터가 생성한 1~9 사이의 중복 없는 3자리 숫자를 최대 9회 안에 맞히는 게임이며, 일반 숫자야구 규칙에 힌트 기능(최대 3회)과 전적/통계 자동 저장 기능을 추가해 구현했습니다.

---

## 2. 게임 규칙 및 진행 방식

### 기본 규칙
- **정답 숫자**: 1~9 사이의 서로 다른 숫자 3자리를 입력합니다. (예: `245`, `369`, `158` / `0` 사용 불가, 중복 숫자 불가)
- **기회 제한**: 총 9회 안에 정답을 맞혀야 합니다.
- **입력 검증**: 3자리가 아니거나, 숫자가 아닌 문자, `0`, 중복 숫자를 입력하면 안내 메시지가 출력되며 회차는 차감되지 않습니다.
- **힌트 기능**: 게임 중 `hint`를 입력하면 정답에 포함된 숫자 1개를 무작위로 알려줍니다.
  - 한 게임당 최대 3회까지 사용 가능하며, 힌트를 써도 시도 횟수는 줄어들지 않습니다.
  - 이미 힌트로 공개된 숫자는 중복으로 다시 나오지 않습니다.

### 판정 기준 (S / B / O)
입력한 3자리 숫자와 정답을 비교해 아래와 같이 판정합니다.
- **S (스트라이크)**: 숫자와 자릿수가 모두 일치할 때
- **B (볼)**: 정답에 포함된 숫자이지만 자릿수가 다를 때
- **O (아웃 / 0S 0B)**: 정답과 일치하는 숫자가 하나도 없을 때

### 게임 진행 흐름
1. **게임 시작**: 프로그램을 실행하면 중복 없는 3자리 정답 숫자가 생성되고 1회차 입력이 시작됩니다.
2. **추측 또는 힌트 입력**: 숫자 3자리를 입력해 `S / B` 결과를 확인하거나, `hint`를 입력해 힌트를 사용합니다.
3. **종료 및 전적 기록**: 9회 안에 `3S`를 달성하면 승리하고, 9회를 모두 소진하면 패배하며 정답이 공개됩니다. 종료 직후 누적 전적(총 경기 수, 승/패, 승률, 평균 시도 횟수, 최소 시도 횟수)이 출력되고 `stats.json`에 저장됩니다.

---

## 3. 실행 예시 (Demo)

<img width="740" height="426" alt="image" src="https://github.com/user-attachments/assets/6ab7a35d-50d3-4544-b67e-22e9e20c3583" />

<img width="601" height="270" alt="image" src="https://github.com/user-attachments/assets/4e091fb3-1c1b-44ba-a47e-180a0583278b" />

<img width="598" height="354" alt="image" src="https://github.com/user-attachments/assets/8051a6ad-c388-47b2-a9d6-f951108880e2" />


---

## 4. 개발 환경 및 사용 패키지
- **개발 언어**: Python `3.10.10` (Python 3.9 이상 권장)
- **사용 패키지**: 별도 외부 라이브러리 설치(`pip install`) 없이 Python 내장 표준 라이브러리만 사용했습니다.
  - `random`: 중복 없는 3자리 정답 생성 및 힌트 숫자 선택 (`engine.py`, `hint.py`)
  - `json`: 누적 전적 데이터 읽기 및 저장 (`stats.py`)
  - `pathlib`: 전적 파일(`stats.json`) 상대 경로 처리 (`stats.py`)

---

## 5. 실행 방법

1. 저장소 클론 및 폴더 이동
```bash
git clone [https://github.com/jaeyoungshin3572/Termproject_Number_Baseball.git](https://github.com/jaeyoungshin3572/Termproject_Number_Baseball.git)
cd Termproject_Number_Baseball
```

2. 게임 실행 (Python 3.9 이상 환경)
```bash
# Windows (Python 런처 사용 시)
py -3 main.py

# 일반 Python 3.9+ 환경 / Mac / Linux
python main.py
# 또는
python3 main.py
```

---

## 6. 팀원 역할 분담 및 파일 구성

<table>
  <thead>
    <tr>
      <th width="90">팀원</th>
      <th width="150">핵심 역할</th>
      <th width="170">담당 파일</th>
      <th>주요 작업 내용</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>신재영</strong></td>
      <td>초기 구축·통합 및 문서화</td>
      <td><code>main.py</code>, <code>requirements.txt</code>, <code>README.md</code></td>
      <td>저장소 생성 및 초기 파일 뼈대·함수 규격 세팅, 메인 게임 루프(9회 시도·힌트 분기·승패/전적 출력·재시작) 연결, 팀원 PR 검토 및 <code>main</code> 머지</td>
    </tr>
    <tr>
      <td><strong>허은진</strong></td>
      <td>생성 및 판정</td>
      <td><code>engine.py</code></td>
      <td>1~9 중 중복 없는 3자리 정답 생성, 입력값 유효성 검사, 스트라이크(S)·볼(B) 판정 로직 구현</td>
    </tr>
    <tr>
      <td><strong>황현서</strong></td>
      <td>힌트</td>
      <td><code>hint.py</code></td>
      <td>게임당 최대 3회 힌트 횟수 관리, 이미 공개된 숫자 제외 후 정답 포함 숫자 1개 무작위 반환, 힌트 소진 안내 처리</td>
    </tr>
    <tr>
      <td><strong>곽선유</strong></td>
      <td>전적 기록</td>
      <td><code>stats.py</code></td>
      <td><code>stats.json</code> 읽기/쓰기(첫 실행 시 자동 생성), 게임 종료 시 승/패 및 시도 횟수 기록, 누적 승률 및 평균·최소 시도 횟수 계산</td>
    </tr>
  </tbody>
</table>
