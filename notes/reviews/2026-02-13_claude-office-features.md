# Claude Office 문서 편집 기능 (Deep Research)

## Metadata
- **Source**: Deep Research (Anthropic 공식, Microsoft 마켓플레이스, 기술 블로그)
- **Type**: research
- **Created**: 2026-02-13
- **Next Review**: 2026-02-14
- **Review Stage**: 1st

---

## 📝 My Summary (Before Checking)
*Claude가 Excel, PPT, Word를 직접 다루는 기능*


---

## ✅ Feynman Style Answer
*12살 아이에게 설명하듯이*

**Claude가 이제 문서 작업도 대신 해줘!**

예전에는 Claude가 조언만 해줬는데, 이제는 직접 Excel, PowerPoint, Word 파일을 만들고 고칠 수 있어. 마치 똑똕한 비서가 내 옆에서 일하는 것처럼!

**어떻게 하는거야?**
1. Claude.ai 웹사이트에서 "파일 만들기" 기능 켜기
2. "3년치 매출 예측 엑셀 만들어줘"라고 말하기
3. Claude가 Python 코드로 파일 생성
4. 완성된 파일 다운로드!

**뭐가 특별한데?**
- ChatGPT도 비슷한 기능이 있는데, Claude는 **npm 패키지**도 설치 가능 (더 강력!)
- Excel/PowerPoint 안에서 직접 Claude와 대화 가능 (Microsoft 앱 연동)
- 만들어진 파일의 **수식을 볼 수 있어서** 투명함

**단점은?**
- 비싸! 한 달에 10만원 이상 (Max 플랜)
- 파일 크기 30MB로 작음
- 물어보는 게 많으면 돈 많이 나감

---

## 🎯 Key Concepts

### 1. 출시 정보
- **출시일**: 2025년 9월 9일 (프리뷰), 10월 21일 정식
- **기술 기반**: Python 3.12.3 + Node.js v18.19.1 샌드박스
- **지원 포맷**: Excel(.xlsx), Word(.docx), PPT(.pptx), PDF

### 2. 사용 방법 3가지
1. **Claude.ai 웹/앱**: Settings > Features > Experimental ON
2. **Excel 애드인**: Ctrl+Option+C로 사이드바 실행
3. **PowerPoint 애드인**: 템플릿 인식 + 구조 생성

### 3. 차별점 (ChatGPT vs)
- ✅ **pip install 가능** (패키지 자유롭게)
- ✅ **Node.js 기본 포함**
- ✅ **셀 단위 인용** (투명성)
- ❌ **파일 크기 30MB** (ChatGPT는 512MB)
- ❌ **가격 $100+/월** (ChatGPT는 $20/월)

### 4. 실제 활용 사례
- **재무 모델**: 3년 매출 예측 + 다중 시나리오
- **데이터 정제**: CSV → 정제된 Excel
- **PDF → PPT**: 보고서 변환
- **금융 분석**: DCF 모델, comps 분석

### 5. 한계 및 주의사항
- **보안**: 프롬프트 인젝션 위험 (악성 파일 주의)
- **정확성**: 복잡한 수식은 검증 필요
- **네트워크**: PyPI/npm/GitHub 외 접근 차단
- **Free 플랜**: 기능 사용 불가

---

## ❓ Recall Questions

### 기본 개념
1. **Claude Office 기능 출시일은?**
   - 2025년 9월 9일 (프리뷰), 10월 21일 정식

2. **지원하는 파일 포맷 4가지는?**
   - Excel(.xlsx), Word(.docx), PowerPoint(.pptx), PDF

3. **기술적 기반은?**
   - Python 3.12.3 + Node.js v18.19.1 샌드박스 환경

### 사용 방법
4. **Claude.ai에서 기능 활성화 방법은?**
   - Settings > Features > Experimental > "Upgraded file creation" ON

5. **Excel 애드인 단축키는?**
   - Ctrl+Option+C

6. **사용 가능한 플랜은?**
   - Max, Team, Enterprise 우선 → Pro 순차 지원 (Free 제외)

### 비교 및 특징
7. **ChatGPT와의 주요 차이점 2가지는?**
   - pip install 가능 (패키지 자유로움)
   - Node.js 기본 포함

8. **Claude의 장점 (투명성 관련)은?**
   - 셀 단위 인용으로 계산 설명 제공

9. **주요 한계 3가지는?**
   - 파일 크기 30MB 제한
   - 높은 가격 ($100+/월)
   - Free 플랜 미지원

### 실전 활용
10. **실제 활용 사례 3가지는?**
    - 재무 모델 생성 (3년 매출 예측)
    - 데이터 정제 (CSV → Excel)
    - PDF → PowerPoint 변환

11. **보안상 주의할 점은?**
    - 프롬프트 인젝션 위험 (악성 파일/웹사이트 주의)

12. **Formula 관련 한계는?**
    - Claude는 값을 읽지만 수식을 직접 재계산하지 않음

---

## 🔍 Detailed Notes

### 출시 정보 및 배경

**출시 일정:**
- 2025년 9월 9일: 프리뷰 발표
- 2025년 10월 21일: 정식 출시
- 2026년 2월 12일: "Claude in Excel and PowerPoint" 웨비나

**기술 스택:**
```
Python 3.12.3
Node.js v18.19.1
서버사이드 샌드박스 환경
```

### 사용 방법 상세

#### 방법 1: Claude.ai 웹/앱
```
1. Settings > Features > Experimental
2. "Upgraded file creation and analysis" 토글 ON
3. 파일 업로드 또는 요구사항 설명
4. Claude와 협업하며 작업
5. Google Drive로 직접 저장 가능
```

#### 방법 2: Claude for Excel (애드인)
**기능:**
- Excel 사이드바에서 직접 대화
- 셀 단위 인용 + 계산 설명
- 수식 의존성 유지하며 수정
- 피벗 테이블 및 차트 생성
- 셀 참조 네비게이션

**제한:**
- 베타/리서치 프리뷰 단계
- 1,000명 초기 사용자 (웨이트리스트)
- Max/Team/Enterprise만 지원

#### 방법 3: Claude for PowerPoint
**기능:**
- 템플릿 인식 (레이아웃, 폰트, 색상, 마스터)
- 자연어에서 전체 덱 구조 생성
- 글머리 기호 → 다이어그램 변환
- 네이티브 차트 추가

### 실제 예시 프롬프트

**재무 모델:**
```
"3년치 매출 예측 모델을 만들어줘.
- 연간 성장률 15%, 20%, 25% 시나리오
- 월별 탭과 연간 요약 탭 구분
- 분산 계산과 시각적 차트 포함
- 기본 Excel 스킬로 유지보수 가능한 수식"
```

**데이터 정제:**
```
"업로드한 CSV 데이터를 정제하고:
- 누락된 값 처리
- 중복 제거
- 기초 통계 분석
- 차트가 포함된 Excel로 출력"
```

**PDF → PPT:**
```
"PDF 연례 보고서를 10페이지 이내 PPT로 변환.
핵심 포인트 시각적 강조, 기업 템플릿 스타일 적용"
```

### Financial Services 고급 스킬

Claude for Financial Services의 6가지 스킬:
1. **Comparable company analysis**: 밸류에이션 배수 및 운영 지표
2. **Discounted cash flow models**: FCF 예측, WACC 계산, 시나리오 토글
3. **Due diligence data packs**: 데이터룸 문서 처리
4. **Company teasers and profiles**: 피치북용 회사 개요
5. **Earnings analyses**: 분기 실적 트랜스크립트 분석
6. **Initiating coverage reports**: 산업 분석 및 밸류에이션

### 경쟁사 비교표

| 기능 | Claude | ChatGPT | Copilot |
|------|--------|---------|---------|
| Excel 생성 | ✅ 직접 .xlsx | ✅ Python 기반 | ✅ Excel 내 직접 |
| PPT 생성 | ✅ 직접 .pptx | ✅ 코드로 생성 | ✅ PPT 내 직접 |
| 파일 크기 | 30MB | 512MB | 365 제한 |
| 코드 실행 | Python + Node.js | Python만 | 제한적 |
| 패키지 설치 | ✅ pip 가능 | 제한적 | ❌ |
| Office 통합 | 애드인 별도 | 없음 | 네이티브 |
| 가격 | $100+/월 | $20/월 | $30/월 |

### 상반되는 관점

**긍정적:**
> "Claude가 조언자에서 활동적인 협업자로 변신. 
> 기술적 구현은 Claude가 처리하고 나는 전략과 컨텍스트만 제공."

**부정적/한계:**
| 한계 | 설명 |
|------|------|
| 파일 크기 | 30MB 제한 (ChatGPT는 512MB) |
| 네트워크 | PyPI/npm/GitHub 외 접근 차단 |
| 보안 | 프롬프트 인젝션 위험 |
| 가격 | Max $100+/월 |
| 수식 | Formula 재계산 불가 |

### 보안 경고 (Anthropic 공식)
> *"이 기능은 Claude에 인터넷 접근 권한을 부여하므로 
> 데이터 유출 위험이 있을 수 있습니다. 
> 채팅을 면접히 모니터링하세요."*

### 다음 단계 제안

| 우선순위 | 제안 | 이유 |
|----------|------|------|
| 1 | 웨비나 시청 | 2026년 2월 12일 실제 사용 사례 확인 |
| 2 | Pro/Max 테스트 | 직접 기능 검증 |
| 3 | 보안 정책 검토 | 조직 내 데이터 처리 정책 확인 |
| 4 | API 접근 확인 | 대량 자동화 시 Code Execution Tool 활용 |
| 5 | ChatGPT A/B 테스트 | 결과물 품질 비교 |

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-13 | - | Created from Deep Research |

---

## 🔗 Related Topics
- ChatGPT Code Interpreter
- Microsoft Copilot
- AI 생산성 도구
- 프롬프트 엔지니어링
- 데이터 분석 자동화
- 금융 모델링

---

*Last Updated: 2026-02-13*
*Source: Deep Research by Sub-agent*
