# 📚 Active Recall Study Server

FastAPI 기반 개인 학습 관리 시스템 (GitHub Pages 대안 - Private)

## 🚀 Quick Start

```bash
cd study_server
./start.sh
```

**접속 URL:**
- 📊 **Dashboard**: http://localhost:8080/dashboard
- 📖 **API Docs**: http://localhost:8080/docs
- 🌐 **API Base**: http://localhost:8080

## 🛠️ Manual Start

```bash
cd study_server
source venv/bin/activate
python3 main.py
```

## 📁 Project Structure

```
study_server/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── start.sh            # Startup script
├── venv/               # Virtual environment
└── README.md           # This file
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info |
| GET | `/dashboard` | HTML Dashboard |
| GET | `/api/stats` | Study statistics |
| GET | `/api/cards` | All study cards |
| GET | `/api/cards/today` | Today's reviews |
| GET | `/api/cards/{id}` | Specific card content |
| POST | `/api/reviews` | Submit review score |
| GET | `/review/{id}` | Review interface |

## 📊 Spaced Repetition Algorithm

| Score | Action | Next Review |
|-------|--------|-------------|
| ⭐⭐⭐⭐⭐ (5) | Advance stage | Stage × Interval |
| ⭐⭐⭐⭐ (4) | Advance stage | Stage × Interval |
| ⭐⭐⭐ (3) | Stay at stage | Same interval |
| ⭐⭐ (2) | Reset to stage 1 | 1 day |
| ⭐ (1) | Reset to stage 1 | 1 day |

**Intervals:** Stage 1→1d, 2→3d, 3→7d, 4→30d, 5→90d

## 🔒 Privacy

- ✅ 모든 데이터는 로컬에 저장
- ✅ 외부 서버와 통신 없음
- ✅ GitHub에 학습 내용 노출 없음

## 📝 Study Card Format

카드는 `memory/study/reviews/*.md`에 저장:

```markdown
# Title

## Metadata
- **Source**: URL or file path
- **Type**: pdf | youtube | article
- **Created**: YYYY-MM-DD
- **Next Review**: YYYY-MM-DD
- **Review Stage**: 1-5

---

## 📝 My Summary (Before Checking)
*Write what you remember BEFORE looking at the original*

---

## ✅ Feynman Style Answer
*Simple explanation*

---

## 🎯 Key Concepts
1. Concept 1
2. Concept 2

---

## ❓ Recall Questions
1. Question 1?
2. Question 2?

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-13 | - | Created |
```

## 🧠 Active Recall Workflow

1. **Dashboard에서 Today's Reviews 확인**: http://localhost:8080/dashboard
2. **Start Review 클릭**: 카드 내용 보기
3. **My Summary 작성** (원본 보기 전에!)
4. **Feynman Answer 확인**: 얼마나 맞았는지 비교
5. **점수 제출**: 1-5점 + 노트
6. **자동 스케줄링**: 다음 리뷰 날짜 계산

## 🚦 Server Management

**Background running:**
```bash
nohup ./start.sh > server.log 2>&1 &
```

**Stop server:**
```bash
pkill -f "uvicorn main:app"
```

## 🔧 Troubleshooting

**Port 8080 already in use:**
```bash
# Change port in main.py
uvicorn main:app --host 0.0.0.0 --port 8081
```

**Cards not showing:**
- Check `memory/study/reviews/` directory exists
- Verify .md files have proper Metadata section

## 📱 Mobile Access

같은 Wi-Fi에 연결된 기기에서:
```
http://YOUR_IP:8080/dashboard
```

IP 확인:
```bash
ifconfig | grep "inet "
```

---

*Built with FastAPI + ❤️*
