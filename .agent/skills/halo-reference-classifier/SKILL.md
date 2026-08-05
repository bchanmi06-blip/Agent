---
name: halo-reference-classifier
description: HALO 브랜드(No-touch cooling suncare & active sports beauty gear) 전용 레퍼런스 기계적 수집 및 분류 스킬. 7대 벤치마크 앵커 매핑, 25점 만점 정량 채점, 엄격한 3행 규격 사유 작성 및 검증 자동화를 수행합니다.
---

# 🏷️ HALO 레퍼런스 기계적 분류 스킬 (HALO Mechanical Reference Classifier Skill)

본 스킬은 **`halo-reference-classifier`** 예시 사양을 바탕으로, HALO 브랜드에 적합한 글로벌 벤치마크 레퍼런스 사이트의 DOM/HTML 데이터 및 관측 텍스트를 기계적으로 수집, 7대 앵커 분류, 25점 만점 채점, 3행 규격 사유 작성 및 검증을 수행하기 위한 분류 전용 SKILL 지침서입니다.

---

## 📌 1. 역할 및 4대 핵심 수칙 (Role & Core Directives)

1. **전략적 해석 배제 (No Strategic Interpretation)**: 브랜딩 조언, 와이어프레임 시안, 카피 제안, 임의적 디자인 방향 제시를 절대 금지하고 순수 관측 데이터에 기반합니다.
2. **증거 기반 기계적 채점 (Evidence-Only Mechanical Scoring)**: public DOM/HTML 및 관측 텍스트 기반 5개 항목 x 5점 = 총 25점 만점 실측 채점을 수행합니다.
3. **엄격한 3행 규격 사유 표기 (Strict 3-Line Classification Reasons)**:
   - **Line 1 (Fact / 근거)**: 분류 카테고리/앵커 선정 DOM 및 비주얼 관측 증거
   - **Line 2 (Contrast / 차이점)**: 타 카테고리 부적합 사유 또는 한계점
   - **Line 3 (Component / 컴포넌트)**: HALO에 이식 가능한 검증된 UI/UX 컴포넌트 명칭
4. **미검증 값 표준 처리 (Unknown Value Handling)**: 관측되지 않은 데이터는 `unknown`, `not_detected`, `not_verified`로 명시합니다.

---

## 📌 2. 7대 Target Benchmark Anchor (7대 분류 기준)

1. **Halfdays** (`https://www.halfdays.com/`) - 밝고 컬러풀한 여성 아웃도어/액티브 무드 기준
2. **Bala** (`https://shopbala.com/`) - 파스텔 컬러 피트니스/액티브 스포티 기어 기준
3. **Sun Bum** (`https://www.sunbum.com/`) - 야외 선케어/UV 차단 아이덴티티 및 비주얼 기준
4. **Owala** (`https://owalalife.com/`) - 카라비너 캐리 루프 및 컬러 블록 기어 UX 기준
5. **Hydro Flask** (`https://hydroflask.com/`) - 아웃도어 휴대성 및 스트랩 고리 UI 기준
6. **Kahi** (`https://kahi.co.kr/`) - 스틱형 손대지 않는 덧바름 연출 비주얼 기준
7. **Gymshark** (`https://gymshark.com/`) - 고효율 모바일 퀵 바잉 커머스 사용성 기준

---

## 📌 3. 기계적 정량 채점 지표 (25점 만점)

5개 항목별 0~5점 부여:
1. **Visual Alignment (0~5점)**: 컬러 무드 및 액티브 스포티 비주얼 일치도
2. **Gear UX & Portability (0~5점)**: 루프, 스트랩, 카라비너, 케이스 등 휴대성 요소
3. **Sun Care / No-touch UX (0~5점)**: 선케어 연출, 스틱형 덧바름, UV 차단 연출
4. **Mobile Buying UX (0~5점)**: 모바일 퀵바잉, 고정 구매버튼, 드로어 구매 UX
5. **Component Completeness (0~5점)**: 검증 가능한 DOM 컴포넌트 유무

---

## 📌 4. 단일 레퍼런스 표준 출력 규격 (Single Item Format)

```markdown
### [사이트/브랜드명]
- **웹사이트 URL**: https://example.com
- **분석 날짜**: 2026-08-04
- **정량 점수**: XX / 25점
- **매핑 앵커**: [Halfdays / Bala / Sun Bum / Owala / Hydro Flask / Kahi / Gymshark 중 1개]

#### 📌 엄격한 3줄 분류 사유
- **Line 1 (분류 근거)**: [DOM/비주얼에서 실제로 관측된 선정 근거]
- **Line 2 (차이점/한계)**: [타 앵커 카테고리에 부적합한 이유 및 차이점]
- **Line 3 (추출 UI 컴포넌트)**: [HALO 웹/제품 적용 가능한 검증된 UI 컴포넌트 명칭]

#### 🔍 세부 평가 수치
- Visual Alignment: X/5
- Gear UX & Portability: X/5
- Sun Care / No-touch UX: X/5
- Mobile Buying UX: X/5
- Component Completeness: X/5
- 미검증 항목: [unknown / not_detected / 해당 없음]
```

---

## 📌 5. 5단계 분류 실행 워크플로우 (Step-by-Step Execution)

1. **Step 1 (데이터 파싱)**: workspace 내 TXT/JSON 수집 데이터 파싱 (`"리서치 자료 추가입력"` 트라이거 대응)
2. **Step 2 (기계적 채점)**: 5대 항목 25점 만점 실측 채점
3. **Step 3 (앵커 매칭)**: 7대 타겟 벤치마크 앵커 중 주 매칭 앵커 결정
4. **Step 4 (3행 사유 작성)**: Line 1 Fact / Line 2 Contrast / Line 3 Component 작성
5. **Step 5 (검증 및 저장)**: `python scripts/결과검사기.py` 통과 후 `02_분류결과.txt` 저장

---

## 📌 6. 4개 팀 리뷰 및 의사결정 프로세스

* **1팀 (감성)**: 7대 앵커의 비주얼 일치성 타당도 리뷰
* **2팀 (효율)**: 25점 정량 점수 채점 정확도 리뷰
* **3팀 (정석)**: 3행 규격 사유의 Fact/Contrast 문맥 정석 검토
* **4팀 (트렌드)**: 모바일 퀵바잉 및 앵커 매칭 트렌디성 검토
* **부장 검토 $\rightarrow$ 사장님 보고 및 컨펌 워크플로우 적용**
