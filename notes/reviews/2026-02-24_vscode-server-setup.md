# VS Code Server (code-server) 설치 및 보안 설정

## Metadata
- **Source**: 대화 (Gerry 설명)
- **Type**: guide
- **Created**: 2026-02-24
- **Next Review**: 2026-02-25
- **Review Stage**: 1

---

## 📝 My Summary (Before Checking)
*code-server는 브라우저에서 VS Code를 실행하는 도구. HTTPS + 랜덤 비밀번호로 보안 설정. 8443 포트 사용.*

---

## ✅ Feynman Style Answer
code-server는 원격에서 브라우저로 VS Code를 쓸 수 있게 해주는 도구다. Homebrew로 설치하고, openssl로 자체 서명 인증서를 만들어 HTTPS를 활성화한다. 보안을 위해 실행 시마다 20자리 랜덤 비밀번호를 생성한다. 같은 네트워크에서는 `https://<Mac-IP>:8443`로 접속 가능.

---

## 🎯 Key Concepts
1. code-server = 브라우저 기반 VS Code
2. HTTPS 설정: 자체 서명 인증서 생성
3. 보안: 환경변수 PASSWORD로 랜덤 비밀번호 생성

---

## ❓ Recall Questions
1. code-server는 무엇이며 왜 유용한가?
2. HTTPS를 활성화하려면 어떤 명령어를 사용하는가?
3. 실행 시마다 랜덤 비밀번호를 생성하는 이유는?

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-24 | - | Created |
