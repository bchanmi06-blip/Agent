---
name: halo-reference-classifier
description: HALO 브랜드(No-touch cooling suncare & active sports beauty gear) 전용 레퍼런스 기계적 수집 및 분류 스킬. 7대 벤치마크 앵커 매핑, 25점 만점 정량 채점, 엄격한 3행 규격 사유 작성 및 검증 자동화를 수행합니다.
---

# 🏷️ HALO 레퍼런스 기계적 분류 스킬 (HALO Mechanical Reference Classifier Skill)

본 스킬은 HALO 브랜드에 적합한 글로벌 벤치마크 레퍼런스 사이트의 DOM/HTML 데이터 및 관측 텍스트를 기계적으로 수집, 7대 앵커 분류, 25점 만점 채점, 3행 규격 사유 작성 및 검증을 수행하기 위한 분류 전용 SKILL 지침서입니다.

> 7대 앵커 목록, 25점 채점 체계, 3행 규격 사유 정의, 미검증 값 처리 규칙, 조직 승인 프로세스 등 공통 규칙은 `통합.md`를 따른다. 아래는 이 Skill 고유의 절차다.

---

## 📌 1. 단일 레퍼런스 표준 출력 규격 (Single Item Format)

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

## 📌 2. 5단계 분류 실행 워크플로우 (Step-by-Step Execution)

1. **Step 1 (데이터 파싱)**: workspace 내 TXT/JSON 수집 데이터 파싱 (`"리서치 자료 추가입력"` 트리거 대응)
2. **Step 2 (기계적 채점)**: 5대 항목 25점 만점 실측 채점
3. **Step 3 (앵커 매칭)**: 7대 타겟 벤치마크 앵커 중 주 매칭 앵커 결정
4. **Step 4 (3행 사유 작성)**: Line 1 Fact / Line 2 Contrast / Line 3 Component 작성
5. **Step 5 (검증 및 저장)**: `python scripts/결과검사기.py` 통과 후 `02_분류결과.txt` 저장

## 📌 3. 팀별 리뷰 관점 (고유 체크포인트)

조직 승인 프로세스 자체는 `통합.md`를 따르되, 분류 단계에서 각 팀이 검토할 고유 관점은 다음과 같다.

* **1팀 (감성)**: 7대 앵커의 비주얼 일치성 타당도 리뷰
* **2팀 (효율)**: 25점 정량 점수 채점 정확도 리뷰
* **3팀 (정석)**: 3행 규격 사유의 Fact/Contrast 문맥 정석 검토
* **4팀 (트렌드)**: 모바일 퀵바잉 및 앵커 매칭 트렌디성 검토
