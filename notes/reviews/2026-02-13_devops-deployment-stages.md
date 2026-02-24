# DevOps Deployment: From Local to Production

## Metadata
- **Source**: 대화 (Gerry 설명)
- **Type**: concept
- **Created**: 2026-02-13
- **Next Review**: 2026-02-14
- **Review Stage**: 1st

---

## 📝 My Summary (Before Checking)
*로컬 개발 → 프로덕션 배포 단계별로 뭘이 필요한지*
라인 추가: 개행문자 테스트

---

## ✅ Feynman Style Answer
*12살 아이에게 설명하듯이*

**우리가 만든 서버는 "개발용 장난감 자동차"야.** 혼자 타고 다니기엔 좋지만, 여러 사람이 타려면 업그레이드가 필요해.

**1단계: Gunicorn** = "여러 기사를 고용하는 거야"
- 원래는 창구직원 1명(uvicorn)이 일함
- 손님 많이 오면 줄 서서 기다려야 함
- gunicorn은 창구직원 4명을 고용해서 동시에 일하게 함

**2단계: Nginx** = "아파트 경비실 할아버지"
- 밖에서 오는 사람들을 안내함
- "편지는 여기로", "배달은 뒤로", "방문객은 기다리세요"
- 보안도 책임짐

**3단계: Systemd** = "자동차 자동 시동 장치"
- 차가 꺼지면(서버 crash) 자동으로 다시 켜줌
- 차를 켤 때마다(부팅) 자동으로 시동 걸어줌
- 고장 로그도 기록해줌

---

## 🎯 Key Concepts

### 1. Development vs Production

| 단계 | 특징 | 도구 |
|:---|:---|:---|
| **Development** | 혼자 개발, 테스트 | uvicorn (단일 프로세스) |
| **Production** | 여러 사용자, 24/7 운영 | gunicorn + nginx + systemd |

### 2. Gunicorn (WSGI Server)
- **역할**: 여러 worker(process)로 요청 분산 처리
- **비유**: 은행 창구 직원 여러 명 고용
- **장점**: 동시 접속 처리, 하나 죽어도 나머지는 계속 작동
- **명령어**: `gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker`

### 3. Nginx (Reverse Proxy + Web Server)
- **역할**: 
  - Reverse Proxy (남들이 못 보게 낮은 포트로 전달)
  - 정적 파일 서빙 (CSS, JS, 이미지는 nginx가 직접)
  - 로드 밸런싱 (여러 서버에 분산)
  - SSL/TLS 처리 (https)
- **비유**: 아파트 경비실 (안내 + 보안)
- **흐름**: 사용자 → nginx(80) → gunicorn(8080) → FastAPI

### 4. Systemd (System Daemon)
- **역할**: 
  - 부팅 시 자동 시작
  - 프로세스 crash 시 자동 재시작
  - 로그 관리 (journalctl)
- **비유**: 자동차 자동 시동 장치
- **설정**: `/etc/systemd/system/이름.service`
- **명령어**: `systemctl start/stop/status/enable`

### 5. Supervisord (Alternative)
- **역할**: systemd와 비슷하지만 Python 친화적
- **장점**: 설정이 더 쉬움, Python 프로젝트에 최적화
- **설정**: `/etc/supervisor/conf.d/이름.conf`
- **비교**: systemd는 Linux 표준, supervisord는 Python 특화

---

## ❓ Recall Questions

### 기본 개념
1. **왜 uvicorn만으론 부족한가요?** 
   - 단일 프로세스라 동시 요청 처리 불가, crash 시 복구 안 됨, 재시작 번거로움

2. **Gunicorn은 뭔가요?**
   - 여러 worker process를 띄워 동시 요청을 분산 처리하는 WSGI 서버

3. **Nginx는 뭔가요?**
   - 리버스 프록시 + 웹 서버. 요청을 낮은 포트로 전달하고, 정적 파일은 직접 서빙, 보안 처리

### 동작 원리
4. **왜 gunicorn worker가 여러 개 필요한가요?**
   - 동시에 여러 사용자 요청을 처리하기 위해. 1명이 일하는 동안 다른 3명은 다음 손님 처리

5. **Nginx와 Gunicorn의 관계는?**
   - Nginx가 80번 포트로 받아서, 동적 요청은 8080번의 gunicorn으로 전달

6. **Systemd는 왜 필요한가요?**
   - 서버 재부팅 시 자동 시작, 프로그램 crash 시 자동 재시작, 로그 중앙 관리

### First Principles
7. **Reverse Proxy가 뭔가요?**
   - 외부에서 들어오는 요청을 낮은 포트의 낭부 서버로 전달하는 중간자

8. **정적 파일 vs 동적 요청의 차이는?**
   - 정적: 미리 만들어진 파일 (CSS, JS, 이미지) → nginx가 직접
   - 동적: 매번 생성되는 데이터 (API 응답) → gunicorn이 FastAPI 통해 생성

9. **Systemd와 Supervisord의 차이는?**
   - systemd: Linux 표준, 모든 서비스 관리, 설정 복잡
   - supervisord: Python 특화, 설정 쉬움, Python 프로젝트에 최적

### 실전
10. **지금 우리 프로젝트에 필요한 단계는?**
    - 현재: uvicorn으로 충분 (개발 단계)
    - 나중: 사용자 많아지면 gunicorn + nginx + systemd

11. **Gunicorn worker 수는 어떻게 정하나요?**
    - 보통 (CPU 코어 수 × 2) + 1
    - 4코어 CPU면: (4 × 2) + 1 = 9개

12. **전체 아키텍처 흐름을 설명하세요.**
    사용자 → nginx(80) → [정적 파일이면 직접 반환]
         ↓ (동적 요청)
         gunicorn(8080) → FastAPI → DB

---

## 🔍 Detailed Notes

### 4단계 배포 아키텍처

```
┌─────────────────────────────────────────────────────────────┐
│                        사용자                                │
└───────────────────────┬─────────────────────────────────────┘
                        │ HTTP/HTTPS
                        ▼
┌─────────────────────────────────────────────────────────────┐
│  [Nginx]                                                    │
│  - 포트 80/443 수신                                          │
│  - SSL/TLS 처리                                              │
│  - 정적 파일 서빙 (/static/)                                  │
│  - 동적 요청은 gunicorn으로 전달                               │
└───────────────────────┬─────────────────────────────────────┘
                        │ proxy_pass
                        ▼
┌─────────────────────────────────────────────────────────────┐
│  [Gunicorn]                                                 │
│  - 포트 8080                                                │
│  - Worker 4개                                              │
│  - Worker 1 ──→ FastAPI                                     │
│  - Worker 2 ──→ FastAPI                                     │
│  - Worker 3 ──→ FastAPI                                     │
│  - Worker 4 ──→ FastAPI                                     │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│  [FastAPI Application]                                      │
│  - 비즈니스 로직 처리                                         │
│  - DB 접근                                                  │
└─────────────────────────────────────────────────────────────┘
```

### Gunicorn 상세

**Worker 종류:**
- `sync`: 기본, 요청 하나씩 순차 처리
- `uvicorn.workers.UvicornWorker`: FastAPI/ASGI용 (async 지원)
- `gevent`: 비동기 I/O

**명령어 옵션:**
```bash
gunicorn main:app \
  -w 4 \                          # worker 4개
  -k uvicorn.workers.UvicornWorker \  # ASGI worker
  --bind 0.0.0.0:8080 \          # 모든 IP의 8080포트
  --access-logfile access.log \   # 접속 로그
  --error-logfile error.log       # 에러 로그
```

### Nginx 설정 상세

```nginx
server {
    listen 80;
    server_name study.local;

    # 정적 파일은 nginx가 직접 (더 빠름)
    location /static/ {
        alias /home/kyong/static/;
        expires 1d;  # 1일 캐싱
    }

    # 동적 요청은 gunicorn으로
    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # 에러 페이지
    error_page 500 502 503 504 /50x.html;
}
```

### Systemd 설정 상세

```ini
[Unit]
Description=Study Server
After=network.target

[Service]
Type=simple
User=kyong
Group=kyong
WorkingDirectory=/home/kyong/.openclaw/workspace/study_server
Environment="PATH=/home/kyong/.openclaw/workspace/study_server/venv/bin"
ExecStart=/home/kyong/.openclaw/workspace/study_server/venv/bin/gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 127.0.0.1:8080
ExecReload=/bin/kill -s HUP $MAINPID
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
```

**주요 옵션:**
- `Restart=on-failure`: 비정상 종료 시 재시작
- `RestartSec=5s`: 5초 후 재시작
- `ExecReload`: 설정 리로드 (kill -HUP)

### Supervisord 설정 상세

```ini
[program:study-server]
command=/home/kyong/.openclaw/workspace/study_server/venv/bin/gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 127.0.0.1:8080
directory=/home/kyong/.openclaw/workspace/study_server
user=kyong
autostart=true
autorestart=true
stopasgroup=true
killasgroup=true
stdout_logfile=/var/log/supervisor/study-server.log
stderr_logfile=/var/log/supervisor/study-server.error.log
```

---

## 🎯 단계별 적용 가이드

### 지금 (개발 단계)
```bash
# uvicorn으로 충분
uvicorn main:app --reload
```

### 테스트 단계 (사용자 1-10명)
```bash
# gunicorn으로 동시 처리
gunicorn main:app -w 2 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8080
```

### 프로덕션 단계 (사용자 많음)
```bash
# nginx + gunicorn + systemd
# nginx가 80번, gunicorn이 8080번, systemd가 관리
```

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-13 | - | Created |

---

## 🔗 Related Topics
- WSGI vs ASGI
- Load Balancing
- SSL/TLS and HTTPS
- Docker and Containerization
- CI/CD Pipeline
- Systemd vs Supervisord

---

*Last Updated: 2026-02-13*
