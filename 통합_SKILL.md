---
name: halo-integrated-master-pipeline
description: 리서치 -> 분류 -> 분석 3단계 엄격 순서 파이프라인 통합 스킬. 읽을 파일, 저장 파일, 버려진 파일 위치를 명시하고 팀원 -> 팀장 -> 부장 순서의 보고 및 사장님 컨펌 워크플로우를 완벽 제어합니다.
---

# 🌐 HALO 통합 마스터 파이프라인 SKILL (HALO Integrated Master SKILL)

본 스킬은 **리서치 MD (`리서치.md`)**, **분류 SKILL (`분류_SKILL.md`)**, **분석 SKILL (`분석_SKILL.md`)** 3개 핵심 축을 하나로 통합하여, 100% 한글 파일명 및 UTF-8 인코딩 환경에서 리서치 $\rightarrow$ 분류 $\rightarrow$ 분석의 엄격한 3단계 순서대로 파이프라인을 가동하고 조직 보고 체계를 실행하기 위한 최종 통합 스킬 지침서입니다.

---

## 🚨 3대 필수 엄격 규칙 (Strict Operational Rules)

### 규칙 1: 파이프라인 실행 순서 강제 (Mandatory Sequential Order)
> **[1단계: 리서치 (Research)] $\rightarrow$ [2단계: 분류 (Classification)] $\rightarrow$ [3단계: 분석 (Analysis)]**  
> (절대로 순서를 뒤바꾸거나 단계를 건너뛸 수 없습니다.)

### 규칙 2: 파일 경로 필수 지정 (Mandatory File Location Mapping)
* **읽을 파일 위치 (Input Files)**
* **저장 파일 위치 (Output Files)**
* **버려진/제외된 파일 저장 위치 (Dropped Files)**

### 규칙 3: 결론 도출 보고 체계 준수 (Mandatory Reporting Hierarchy)
> **[1단계: 팀원 8명 의견 수집] $\rightarrow$ [2단계: 팀장 4명 회의 & 2개안 선출] $\rightarrow$ [3단계: 부장의 최적 1개안 선정 & 사장님 컨펌 보고]**

---

## 📌 1단계: 파이프라인 단계별 실행 상세 (Sequential Pipeline)

### 🔍 Phase 1: 리서치 (Research)
- **작업 내용**: HALO 브랜드 (No-touch cooling suncare & active sports beauty gear) 관련 200개 글로벌 레퍼런스 사이트 원시 텍스트 및 DOM 구조 데이터 수집.
- **7대 벤치마크 앵커 설정**: Halfdays, Bala, Sun Bum, Owala, Hydro Flask, Kahi, Gymshark.

### 🏷️ Phase 2: 분류 (Classification)
- **작업 내용**: 수집된 데이터를 7대 앵커에 매칭하고, 5개 지표(비주얼, 휴대성, 노터치, 모바일, 컴포넌트) 기반 **25점 만점 기계적 실측 채점** 수행.
- **3행 규격 사유 작성**: 
  - **Line 1 (Fact / 근거)**: DOM 및 비주얼 실측 근거
  - **Line 2 (Contrast / 차이점)**: 타 앵커 부적합 사유 및 한계점
  - **Line 3 (Component / 컴포넌트)**: HALO 이식 검증 컴포넌트 명칭

### 📊 Phase 3: 분석 (Analysis)
- **작업 내용**: 6대 기준별 정밀 정량/정성 분석, 4대 패턴 그룹화, UTF-8 한글 3종 독립 보고서 생성 및 **`python scripts/결과검사기.py` [PASS]** 품질 검증 수행.

---

## 📂 2단계: 파일 위치 경로 명세 (File Directory Mapping)

### 📥 1. 읽을 파일 위치 (Input File Paths)
* `C:\Users\SBS\pcm\리서치.md` (리서치 베이스라인 기준)
* `C:\Users\SBS\pcm\docs\reference-baseline.md` (7대 앵커 73개 레퍼런스 기준)
* `C:\Users\SBS\pcm\HALO_레퍼런스_리서치_1차배치.txt` (1차 수집 텍스트)
* `C:\Users\SBS\pcm\data\reference_candidates.json` (레퍼런스 후보군 JSON)
* `C:\Users\SBS\pcm\data\existing-references.json` (기존 레퍼런스 DB)
* `C:\Users\SBS\pcm\halo-client-analysis-brief.txt` (클라이언트 요구사항 브리프)

### 📤 2. 저장 파일 위치 (Output File Paths)
* `C:\Users\SBS\pcm\output\01_검증전_7단계_초안.txt` (1차 관측 수집 초안)
* `C:\Users\SBS\pcm\output\02_검증후_최종분석_완성본.txt` (검증 통과 최종본)
* `C:\Users\SBS\pcm\output\01_자료목록.txt` (레퍼런스 인벤토리)
* `C:\Users\SBS\pcm\output\02_분류결과.txt` (25점 점수 및 3행 사유 분류본)
* `C:\Users\SBS\pcm\output\03_종합분석보고서.txt` (종합 분석 보고서)
* `C:\Users\SBS\pcm\output\홈페이지별분석_001-100.txt` (메모장당 100개 제한 분할본)
* `C:\Users\SBS\pcm\output\전체비교분석.txt` (전체 비교 및 패턴 분석)
* `C:\Users\SBS\pcm\output\최종인사이트.txt` (최종 인사이트 및 근거 URL)
* `C:\Users\SBS\pcm\통합.md` (통합 마스터 보고서)
* `C:\Users\SBS\pcm\통합_SKILL.md` (본 통합 스킬 파일)

### 🗑️ 3. 버려진/제외된 파일 저장 위치 (Dropped / Excluded File Paths)
* `C:\Users\SBS\pcm\data\excluded-references.json` (조건 미달 제외 레퍼런스)
* `C:\Users\SBS\pcm\data\reference_drops.json` (수집 오류/탈락 레퍼런스)
* `C:\Users\SBS\pcm\data\reference_duplicates.json` (중복 수집 드롭 레퍼런스)
* `C:\Users\SBS\pcm\HALO_레퍼런스제외_최종.txt` (최종 제외 사이트 사유 목록)

---

## 👔 3단계: 팀원 $\rightarrow$ 팀장 $\rightarrow$ 부장 보고 및 사장님 컨펌 워크플로우

```mermaid
flowchart TD
    A["1. 팀원 8명 (1~4팀) 아이디어 & 피드백 제출"] --> B["2. 팀장 4명 회의 (치열한 토론으로 최종 2개 후보안 선출)"]
    B --> C["3. 부장 검토 (최적의 1개안 선택 및 보고서 작성)"]
    C --> D{"4. 사장님 최종 컨펌"}
    D -- 승인 (컨펌) --> E["프로젝트 최종 확정 및 즉시 실행"]
    D -- 반려 (미컨펌) --> A
```

### 👥 1. 팀원 8명 보고 (1단계)
* **1팀 (감성 & 창의파)**: 팀원 A1, 팀원 A2 (감성 스토리텔링 및 미학적 웰컴 비주얼 피드백)
* **2팀 (직관 & 효율파)**: 팀원 B1, 팀원 B2 (20px+ 빅폰트, 고대비, 1-Click CTA 동선 피드백)
* **3팀 (고연령 & 정석파)**: 팀원 C1, 팀원 C2 (정통 클래식 3단 레이아웃 및 신뢰 배지 피드백)
* **4팀 (저연령 & 트렌드파)**: 팀원 D1, 팀원 D2 (카라비너 스와치 모듈 & 숏폼/AI 음성 피드백)

### ⚔️ 2. 팀장 4명 보고 (2단계)
* **1팀장, 2팀장, 3팀장, 4팀장 긴급 회의**: 각 팀원 8명의 피드백을 대조 검토하여 **최종 2개 후보안**으로 압축 선출.
  * **[후보 1안]**: 직관적 고효율 & 빅폰트 모바일 UI
  * **[후보 2안]**: 정석 신뢰감 & 따뜻한 스포티 감성 UX

### 👔 3. 부장 최종 보고 (3단계)
* **부장 (나)**: 2개 후보안의 장단점을 최종 종합하여 **최적의 1개 안**을 확정하고 사장님께 최종 컨펌 보고서 제출.
* **사장님 결재 (컨펌/미컨펌)** 요청.
