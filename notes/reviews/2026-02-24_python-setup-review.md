# Python 환경 설정 복습

## Metadata
- **Source**: 대화 (Gerry 설명)
- **Type**: concept
- **Created**: 2026-02-24
- **Next Review**: 2026-02-25
- **Review Stage**: 1

---

## 📝 My Summary (Before Checking)
*macOS는 기본적으로 python3만 제공. Python 3.11은 AI Agent 개발 표준. 시스템 Python은 삭제하면 안 됨.*

---

## ✅ Feynman Style Answer
macOS에서 `python` 명령어가 안 되는 이유는 macOS가 `python3`만 제공하기 때문이다. Homebrew로 Python 3.11을 설치하면 `python` 명령어도 사용 가능. Python 3.11은 AI Agent 개발 표준으로, LangGraph 등 주요 라이브러리와 호환성이 좋다. 시스템 Python(3.9.6)은 macOS 시스템 도구가 사용하므로 절대 삭제하면 안 된다.

---

## 🎯 Key Concepts
1. macOS는 python3만 제공 (python은 심볼릭 링크 없음)
2. Python 3.11 = AI Agent 개발 표준 (호환성 + 성능)
3. 시스템 Python 삭제 시 macOS 시스템 도구 오류 발생

---

## ❓ Recall Questions
1. macOS에서 `python` 명령어가 안 되는 이유는?
2. 왜 Python 3.11을 추천하는가? (최신 3.12가 아닌 이유)
3. 시스템 Python을 삭제하면 안 되는 이유는?

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-24 | - | Created |
