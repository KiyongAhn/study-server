# OpenClaw 스킬 분석 - GitHub, Coding Agent, Agent Browser

## Metadata
- **Source**: ClawdHub / Reddit / GitHub
- **Type**: analysis
- **Created**: 2026-02-24
- **Next Review**: 2026-02-27
- **Review Stage**: 1

---

## 📝 My Summary (Before Checking)

OpenClaw 스킬 3개를 분석했습니다. GitHub(코드 관리), Coding Agent(코딩 위임), Agent Browser(웹 자동화)는 각각 개발 워크플로우의 다른 측면을 담당합니다. 인기도와 Kiyong의 상황에 맞게 우선순위를 정했습니다.

---

## ✅ Feynman Style Answer

### GitHub 스킬
GitHub 스킬은 `gh` CLI를 래핑하여 에이전트가 GitHub 작업을 CLI로 수행하게 합니다. Issue/PR 생성, CI 모니터링, 코드 리뷰 등을 대화 중 바로 실행할 수 있습니다. 개발자의 "기본" 스킬로 자리잡았습니다.

### Coding Agent 스킬
Coding Agent 스킬은 Codex, Claude Code, OpenCode 등의 코딩 에이전트를 백그라운드에서 실행하게 합니다. workdir로 컨텍스트를 격리하고, 병렬 처리로 여러 작업을 동시에 수행할 수 있습니다. 에이전트가 에이전트를 고용하는 구조입니다.

### Agent Browser 스킬
Agent Browser 스킬은 Rust 기반 headless 브라우저(agent-browser CLI)를 제어합니다. refs(@e1, @e2)로 요소를 참조하고, snapshot으로 페이지를 분석하며, 폼 입력/클릭/스크래핑 등을 자동화합니다.

---

## 🎯 Key Concepts

### 1. GitHub 스킬 상세 분석

#### 인기도
| 지표 | 추정치 |
|------|--------|
| **ClawHub ranking** | 상위 10위 내 |
| **Download 수** | 수천 ~ 수만 |
| **커뮤니티 mention** | 매우 높음 (모든 추천 글에 등장) |
| **SKILL.md 길이** | 36줄 (간결, 핵심만) |

#### OpenClaw Agent 향상
| 영역 | 향상 내용 |
|------|----------|
| **속도** | CLI 기반 → 브라우저보다 10배 빠름 |
| **컨텍스트 유지** | 대화 흐름 안 끊김 |
| **자동화** | CI/CD 상태 모니터링 가능 |
| **데이터 추출** | JSON 출력 + jq 필터링 |
| **멀티 리포** | `--repo`로 어떤 리포든 접근 |

#### Use Case 예시
```bash
# Issue 생성
gh issue create --repo KiyongAhn/langgraph-skills-v3 \
  --title "Bug fix" --body "Details..."

# PR 체크 상태 확인
gh pr checks 12 --repo KiyongAhn/kiyong-agent-workspace

# 최근 워크플로우 실행 결과
gh run list --limit 5
```

---

### 2. Coding Agent 스킬 상세 분석

#### 인기도
| 지표 | 추정치 |
|------|--------|
| **ClawHub ranking** | 상위 15위 내 |
| **Download 수** | 수천 |
| **커뮤니티 mention** | 높음 (병렬 처리 유명) |
| **SKILL.md 길이** | 240+ 줄 (매우 상세) |

#### 지원 에이전트
- **Codex CLI** (OpenAI) - `gpt-5.2-codex`
- **Claude Code** (Anthropic)
- **OpenCode**
- **Pi Coding Agent**

#### OpenClaw Agent 향상
| 영역 | 향상 내용 |
|------|----------|
| **비동기 처리** | background 모드로 작업 위임 |
| **병렬 처리** | git worktree + 여러 세션 |
| **컨텍스트 격리** | workdir로 "작은 상자" 생성 |
| **모니터링** | process:log/poll로 진행 확인 |
| **다양한 에이전트** | 작업 특성에 맞는 선택 |

#### 패턴: workdir + background
```bash
# 작업 위임
bash workdir:~/project background:true \
  command:"codex --yolo 'Build feature X'"

# 모니터링
process action:log sessionId:XXX
process action:poll sessionId:XXX
```

#### ⚠️ 주의사항
- **~/clawd/에서 NEVER 실행** (soul.md 읽음)
- **PR 리뷰는 /tmp에 클론** (현재 인스턴스 보호)
- **--yolo는 dangerous** (샌드박스 없음)

---

### 3. Agent Browser 스킬 상세 분석

#### 인기도
| 지표 | 추정치 |
|------|--------|
| **ClawHub ranking** | 상위 20위 내 |
| **Download 수** | 수천 |
| **커뮤니티 mention** | 중간 ~ 높음 |
| **SKILL.md 길이** | 340+ 줄 (거의 문서 수준) |

#### 기반 기술
- **agent-browser CLI** (Rust + Node.js fallback)
- **refs 시스템**: @e1, @e2로 요소 참조
- **snapshot**: 페이지 구조 분석
- **sessions**: 병렬 브라우저

#### OpenClaw Agent 향상
| 영역 | 향상 내용 |
|------|----------|
| **refs 시스템** | @e1, @e2로 요소 참조 |
| **snapshot** | 페이지 구조 분석 |
| **semantic locators** | role, text, label로 찾기 |
| **상태 저장/복원** | auth.json으로 세션 유지 |
| **병렬 세션** | --session으로 여러 브라우저 |
| **비디오 녹화** | 작업 과정 기록 |

#### 핵심 명령어
```bash
# 페이지 열기
agent-browser open https://example.com

# 상호작용 요소 분석
agent-browser snapshot -i

# 입력 및 클릭
agent-browser fill @e1 "username"
agent-browser click @e2

# 세션 저장
agent-browser state save auth.json
```

---

## ❓ Recall Questions

1. GitHub 스킬의 인기도와 핵심 가치는?
2. Coding Agent 스킬의 "workdir + background" 패턴의 장점은?
3. Agent Browser 스킬의 refs 시스템은 어떤 문제를 해결하는가?

---

## 📊 세 스킬 비교

| 스킬 | 인기도 | 핵심 가치 | Kiyong 적합도 | 복잡도 |
|------|--------|----------|---------------|--------|
| **github** | ⭐⭐⭐⭐⭐ | 코드 관리 자동화 | ⭐⭐⭐⭐⭐ | 낮음 |
| **coding-agent** | ⭐⭐⭐⭐☆ | 코딩 작업 위임/병렬화 | ⭐⭐⭐⭐⭐ | 높음 |
| **agent-browser** | ⭐⭐⭐⭐☆ | 웹 자동화/정보 추출 | ⭐⭐⭐⭐☆ | 중간 |

---

## 🎯 추천 설치 순서

1. **github** (필수) - 코드 관리 기본
2. **coding-agent** (권장) - 개발 생산성 극대화
3. **agent-browser** (선택) - 필요시 웹 자동화

---

## 📚 참고 링크

- **GitHub 스킬**: https://github.com/openclaw/skills/tree/main/skills/steipete/github
- **Coding Agent 스킬**: https://github.com/openclaw/skills/tree/main/skills/steipete/coding-agent
- **Agent Browser 스킬**: https://github.com/openclaw/skills/tree/main/skills/thesethrose/agent-browser
- **ClawHub**: https://clawdhub.com

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-24 | - | Created |
