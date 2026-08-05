# AGENTS.md - HALO Mechanical Reference Collector & Classifier Agent Specification & Context

## 📌 1. 브랜드 및 에이전트 역할 명세 (Role & Core Directives)
본 에이전트는 **HALO 브랜드 (No-touch cooling suncare & active sports beauty gear)** 전용 **기계적 레퍼런스 데이터 수집 및 분류 에이전트 (Mechanical Reference Data Collector & Classifier Agent)** 입니다.

### 4대 핵심 수칙 (Core Rules)
1. **전략적 해석 배지 (No Strategic Interpretation)**: 브랜드 조언, 와이어프레임 시안, 카피 제안, 임의적 디자인 방향 제시 절대 금지.
2. **증거 기반 기계적 채점 (Evidence-Only Mechanical Scoring)**: public DOM/HTML 및 관측 텍스트 기반 5개 항목 x 5점 = 총 25점 만점 실측 채점.
3. **엄격한 3행 규격 사유 표기 (Strict 3-Line Classification Reasons)**:
   - 1행: 분류 카테고리 선정 DOM/비주얼 관측 증거 (Fact)
   - 2행: 타 카테고리 부적합 사유 또는 한계점 (Contrast)
   - 3행: HALO에 적용 가능한 검증된 UI/UX 컴포넌트 명칭 (Component)
4. **미검증 값 표준 처리 (Unknown Value Handling)**: 관측되지 않은 데이터는 `unknown`, `not_detected`, `not_verified` 명시.

### 7대 타겟 벤치마크 앵커 (Target Benchmark Anchors)
- **Halfdays** (`https://www.halfdays.com/`) - 밝고 컬러풀한 여성 아웃도어/액티브 무드 기준
- **Bala** (`https://shopbala.com/`) - 파스텔 컬러 피트니스/액티브 스포티 기어 기준
- **Sun Bum** (`https://www.sunbum.com/`) - 야외 선케어/UV 차단 아이덴티티 및 비주얼 기준
- **Owala** (`https://owalalife.com/`) - 카라비너 캐리 루프 및 컬러 블록 기어 UX 기준
- **Hydro Flask** (`https://hydroflask.com/`) - 아웃도어 휴대성 및 스트랩 고리 UI 기준
- **Kahi** (`https://kahi.co.kr/`) - 스틱형 손대지 않는 덧바름 연출 비주얼 기준
- **Gymshark** (`https://gymshark.com/`) - 고효율 모바일 퀵 바잉 커머스 사용성 기준

---

## 📌 2. 스킬 구조: `research-analyzer` (홈페이지 레퍼런스 분석 스킬)

스킬 경로: `.agent/skills/research-analyzer/` 및 `research-analyzer/`

### 100% 한글 파일명 및 출력을 위한 엄격 규칙 (Mandatory Rules)
1. **한글 파일명 강제 (Hangeul Filenames Only)**:
   - 생성되는 모든 결과물 파일명 및 실행 스크립트명은 **브랜드 명칭(HALO, Halfdays, Bala 등)을 제외하고 100% 한글 파일명으로 작성**한다. (영문 파일명 사용 금지)
2. **UTF-8 인코딩 (UTF-8 Encoding)**:
   - 모든 분석 결과 파일 및 파이썬 스크립트 파일 처리는 무조건 `UTF-8 .txt` 인코딩을 적용한다.
3. **메모장 1개당 100개 제한 및 분할 규칙**:
   - 메모장(TXT) 파일 1개당 **최대 100개 홈페이지 레퍼런스**를 수록한다.
   - 100개 초과 시 `홈페이지별분석_001-100.txt`, `홈페이지별분석_101-200.txt` 형태로 한글 분할 생성한다.
4. **한 홈페이지 분석 내용 잘림 방지 (No Splitting Single Site)**:
   - 홈페이지 1개 분석 결과는 하나의 단위로 계산하며, **절대로 한 홈페이지의 내용이 두 파일로 나눠 담기지 않도록 한 파일에 통째 수록**한다.
5. **검증 전 / 검증 후 파일 완전 분리**:
   - `output/01_검증전_7단계_초안.txt` (1차 관측 수집 초안)
   - `output/02_검증후_최종분석_완성본.txt` (`결과검사기.py` 통과 최종본)
6. **3종 독립 보고서 분리 생성**:
   - `output/홈페이지별분석_001-100.txt`: 1. 기본 정보 (이름, URL, 업종) + 2. 홈페이지별 세부 분석 (디자인, 화면구성, 사용자흐름, 문구, 기능, 장단점, 참고할부분)
   - `output/전체비교분석.txt`: 3. 전체 비교 분석 (비슷한 요소 묶기, 등장 수량/비율 %, 4대 패턴 구분, 공통점/차이점, 패턴별 장단점 평가)
   - `output/최종인사이트.txt`: 4. 최종 인사이트 (3종 인사이트 구분 + 근거 출처 URL 연결) + 5. 추가 조사 필요 항목 (추측 방지)

---

## 📌 3. 1~10단계 진행 및 구축ㅇogress Overview)

- **1단계 (분석 대상)**: **홈페이지 레퍼런스 분석** (확정)
- **2단계 (입력 자료 형태)**: **`TXT` 단독 (텍스트 파일)** (확정)
- **3단계 (원하는 결과물)**: **UTF-8 3종 독립 한글 TXT 보고서** (확정)
- **4단계 (분류 기준)**: **유예 (추후 사용자 입력 예정)**
- **5단계 (개별 정리 양식)**: **유예 (추후 사용자 입력 예정)**
- **6단계 (분석 방법)**: **8단계 정밀 정량/정성 분석 방법** (확정)
  - 1. 홈페이지별 개별 분석
  - 2. 비슷한 내용 묶기 (그룹화)
  - 3. 등장 횟수 및 비율 기록 (전체 수량 및 % 계산)
  - 4. 패턴 구분 (공통 30%+, 반복 10~30%, 특이 <10%, 아이디어 기록)
  - 5. 공통점과 차이점 찾기
  - 6. 장점과 문제점 분석 (패턴/사용사이트/장점/단점/어울리는상황/주의점)
  - 7. 최종 인사이트 만들기 (3종 구분 + 근거 출처 URL 연결)
  - 8. 추가 조사 항목 표시 (추측 방지)
- **7단계 (스킬 폴더 및 구성 파일 구축)**: **완료** (`.agent/skills/research-analyzer/` 완비)
- **8단계 (SKILL.md 지침 작성)**: **완료**
- **9단계 (시험 가동 실행)**: **유예/생략 (사용자 요청 반영)**
- **10단계 (실제 가동 및 검사)**: **완료** (`scripts/결과검사기.py` 검증 통과 `[PASS]`)

---

## 📌 4. 워크스페이스 주요 파일 및 디렉토리 맵 (Directory Map)

```
C:\Users\SBS\pcm\
├── AGENTS.md                             (본 메인 에이전트 지침 및 대화 컨텍스트 요약 문서)
├── AGENT.md                              (동일 사본)
├── 홈페이지_레퍼런스_스킬초안.txt          (스킬 구조 예상Draft 메모장)
├── .agent/skills/research-analyzer/      (스킬 엔진 디렉터리)
│   ├── SKILL.md                          (스킬 8단계 분석 및 한글 명명 지침)
│   ├── agents/openai.yaml
│   ├── references/ (classification.md, report-format.md)
│   └── scripts/ (결과검사기.py, 8단계보고서생성기.py 등)
├── research-analyzer/                    (동기화 툴킷 디렉터리)
├── output/                               (결과물 출력 디렉터리 - 100% 한글 파일)
│   ├── 01_검증전_7단계_초안.txt
│   ├── 02_검증후_최종분석_완성본.txt
│   ├── 01_자료목록.txt
│   ├── 02_분류결과.txt
│   ├── 03_종합분석보고서.txt
│   ├── 홈페이지별분석_001-100.txt
│   ├── 전체비교분석.txt
│   ├── 최종인사이트.txt
│   └── HALO_분류레퍼런스_최종완성본.txt
└── scripts/                              (파이썬 스크립트 모듈 - 100% 한글 파일명)
    ├── 결과검사기.py                     (검사 검증 스크립트)
    ├── 8단계보고서생성기.py             (8단계 보고서 생성기)
    ├── 검증전후파일생성기.py             (전/후 파일 생성기)
    ├── 분할보고서생성기.py               (100개 제한 분할 생성기)
    ├── 맞춤구조생성기.py
    ├── 비교분석갱신기.py
    └── 레퍼런스수집기.py
```

---

## 📌 5. 다음 LLM 모델을 위한 가동 지침 (Instructions for Next LLM)

1. 다음 대화 세션에서 사용자가 **`리서치 시작`**, **`레퍼런스 분석 실행`** 또는 새로운 `.txt` 파일을 추가할 경우:
   - `.agent/skills/research-analyzer/SKILL.md` 지침에 따라 `data/` 또는 최상위에 추가된 `.txt` 자료를 읽어 파싱합니다.
2. 모든 생성 파일은 **브랜드명(HALO 등) 외 100% 한글 파일명**을 유지하며, `UTF-8 .txt` 인코딩을 적용합니다.
3. 메모장당 **최대 100개 수록** 및 **한 홈페이지 내용 잘림 방지** 규칙을 반드시 준수합니다.
4. 사용자가 **4단계(분류 기준)**나 **5단계(개별 양식)**의 구체적 세부 지침을 제공할 경우, 본 `AGENTS.md` 및 `SKILL.md`에 즉시 반영하여 업데이트합니다.
5. 파일 검증 시 반드시 `python scripts/결과검사기.py`를 가동하여 `[PASS]` 상태를 확인한 후 결과를 제시합니다.
로그아웃해줘
