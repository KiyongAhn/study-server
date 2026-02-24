# 포트 사용 현황 확인 및 종료 방법

## Metadata
- **Source**: 대화 (Gerry 설명)
- **Type**: command
- **Created**: 2026-02-24
- **Next Review**: 2026-02-25
- **Review Stage**: 1

---

## 📝 My Summary (Before Checking)
*lsof 명령어로 포트를 사용 중인 프로세스를 확인하고, kill 또는 pkill로 종료할 수 있다.*

---

## ✅ Feynman Style Answer

### 🔍 포트 사용 확인
포트가 이미 사용 중인지 확인하려면 `lsof` 명령어를 사용한다. macOS에서는 `lsof -i :포트번호`로 해당 포트를 사용 중인 프로세스를 확인할 수 있다. 출력 결과에서 COMMAND, PID, USER 등을 확인할 수 있다.

### 🛑 프로세스 종료 방법
확인한 PID를 이용해 `kill PID`로 종료하거나, 프로세스 이름으로 `pkill -f "프로세스명"`으로 종료할 수 있다. 강제 종료는 `-9` 옵션을 추가한다.

---

## 🎯 Key Concepts

### 1. 포트 사용 확인 명령어

| 방법 | 명령어 | 설명 |
|------|--------|------|
| **lsof** | `lsof -i :8080` | 특정 포트 사용 프로세스 확인 |
| **netstat** | `netstat -anv | grep 8080` | 네트워크 연결 상태 확인 |
| **sockstat** | `sudo lsof -iTCP -sTCP:LISTEN -n -P | grep 8080` | LISTEN 상태 포트 확인 |

### 2. 실행 예시
```bash
$ lsof -i :8080
COMMAND   PID   USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
Python  12345  kyong    3u  IPv4 0x...      0t0  TCP *:8080 (LISTEN)
```
→ PID 12345인 Python 프로세스가 8080 사용 중

### 3. 프로세스 종료 방법

| 방법 | 명령어 | 설명 |
|------|--------|------|
| **kill** | `kill 12345` | PID로 종료 |
| **kill (강제)** | `kill -9 12345` | PID로 강제 종료 |
| **pkill** | `pkill -f "uvicorn main:app"` | 프로세스 이름으로 종료 |
| **pkill (포트)** | `pkill -f ":8080"` | 특정 포트 사용 프로세스 종료 |

---

## ❓ Recall Questions

1. 8080 포트를 사용 중인 프로세스를 확인하는 명령어는?
2. PID 12345인 프로세스를 강제 종료하는 명령어는?
3. "uvicorn main:app" 프로세스를 이름으로 종료하는 명령어는?

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-24 | - | Created |
