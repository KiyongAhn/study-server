# Anthropic Claude Skills Complete Guide

## Metadata
- **Source**: https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf
- **Type**: pdf
- **Created**: 2026-02-13
- **Next Review**: 2026-02-14
- **Review Stage**: 1st

---

## 📝 My Summary (Before Checking)
*Write what you remember BEFORE looking at the original*


---

## ✅ Feynman Style Answer
*12살 아이에게 설명하듯이*

**Claude Skill은 똑똑한 레시피 폴다어야!**

Claude에게 "이런 일 할 때는 이렇게 해!"라고 가르쳐두는 거야. 한 번 가르치면 매번 설명할 필요 없이 Claude가 알아서 해줘.

**폴다어 안에는 뭐가 있나?**
- `SKILL.md` (필수): 레시피 본문
- `scripts/` (선택): 실행할 코드
- `references/` (선택): 참고 자료
- `assets/` (선택): 템플릿, 이미지 등

**MCP와의 관계?**
- MCP = 프로페셔널 주방 (도구, 재료)
- Skill = 레시피 (만드는 방법)
- 둘 같이 쓰면 사용자가 복잡한 요리도 쉽게 만들 수 있어!

**Progressive Disclosure (3단계 공개):**
1. **YAML Frontmatter**: 항상 Claude에게 알려줌 → "이런 상황에서는 내 쓰세요"
2. **SKILL.md 본문**: 필요할 때만 보여줌 → 상세 지침
3. **연결된 파일**: 정말 필요할 때만 → 추가 자료

이렇게 하면 토큰 낭비 없이 효율적으로 작동!

---

## 🎯 Key Concepts (3-5 keywords)
1. **Progressive Disclosure**: 토큰 절약을 위한 3단계 로딩 시스템
2. **MCP + Skills**: 도구(MCP) + 지식(Skill) = 완전한 솔루션
3. **YAML Frontmatter**: Skill 트리거 조건 정의 (가장 중요!)
4. **Composability**: 여러 Skill 동시에 로드 가능
5. **Use Case Categories**: 문서생성 / 워크플로우자동화 / MCP강화

---

## ❓ Recall Questions

### Chapter 1: Fundamentals
1. **Skill의 4가지 구성요소는?** (필수 vs 선택)
   - ✅ SKILL.md (필수)
   - 🔧 scripts/ (선택)
   - 📚 references/ (선택)
   - 🎨 assets/ (선택)

2. **Progressive Disclosure의 3단계는?**
   - Level 1: YAML frontmatter (항상 로드)
   - Level 2: SKILL.md body (관련될 때 로드)
   - Level 3: Linked files (필요할 때 탐색)

3. **MCP와 Skill의 "주방" 비유로 설명하면?**
   - MCP = 주방 (도구, 재료, 장비)
   - Skill = 레시피 (만드는 방법)
   - 함께 쓰면 복잡한 작업도 쉬워짐

4. **Skill folder 이름 규칙은?**
   - ✅ kebab-case: `notion-project-setup`
   - ❌ No spaces: `Notion Project Setup`
   - ❌ No underscores: `notion_project_setup`
   - ❌ No capitals: `NotionProjectSetup`

5. **SKILL.md 파일명 규칙은?**
   - 정확히 `SKILL.md` (대소문자 sensitive)
   - ❌ SKILL.MD, skill.md 등 변형 불가

### Chapter 2: Planning and Design
6. **YAML frontmatter에서 description 필드에 반드시 포함해야 할 2가지는?**
   - What the skill does (무엇을 하는가)
   - When to use it (언제 사용하는가 - 트리거 조건)

7. **3가지 주요 skill 사용 사례 카테고리는?**
   - **Category 1**: Document & Asset Creation (문서/디자인 생성)
   - **Category 2**: Workflow Automation (다단계 프로세스 자동화)
   - **Category 3**: MCP Enhancement (MCP에 워크플로우 가이드 추가)

8. **성공 기준 (Success Criteria)의 정량적/정성적 지표는?**
   - 정량: 90% 트리거 성공률, X개 툴 콜, 0 실패 API 콜
   - 정성: 사용자가 다음 단계 묻지 않음, 일관된 결과, 첫 시도 성공

9. **Security restrictions (금지된 것)은?**
   - XML angle brackets (< >) 사용 금지
   - "claude" 또는 "anthropic" 이름 사용 금지 (reserved)

10. **좋은 description vs 나쁜 description 예시?**
    - ✅ Good: 구체적이고 실행 가능, 트리거 구문 포함
    - ❌ Bad: 모호함, 트리거 누락, 너무 기술적

### Chapter 3: Testing and Iteration
11. **3가지 테스트 유형은?**
    - **Triggering tests**: Skill이 적절한 때 로드되는가?
    - **Functional tests**: 올바른 출력을 생성하는가?
    - **Performance comparison**: Skill 사용 전후 비교

12. **Undertriggering vs Overtriggering 신호와 해결책은?**
    - Undertriggering: 로드 안 됨 → description에 키워드 추가
    - Overtriggering: 관련없는 쿼리에 로드 → 더 구체적/부정 트리거 추가

### Chapter 4: Distribution and Sharing
13. **Skill 배포 방법 3가지는?**
    - Claude.ai: Settings > Capabilities > Skills에 업로드
    - Claude Code: skills 디렉토리에 폴다어 배치
    - API: `/v1/skills` 엔드포인트로 프로그래밍 방식 관리

---

## 🔍 Detailed Notes

### Chapter 1: Fundamentals (p.4-6)

**What is a skill?**
- 폴다어 구조: SKILL.md + scripts/ + references/ + assets/
- Progressive Disclosure: 3단계 로딩으로 토큰 최적화
- Composability: 여러 skill 동시 로드
- Portability: Claude.ai, Claude Code, API 모두 동일 작동

**MCP + Skills Analogy (주방 비유)**
```
MCP (Connectivity)          Skills (Knowledge)
─────────────────────       ─────────────────────
Connects Claude to          Teaches Claude how
your service                to use effectively
(Notion, Linear, etc.)      
                            
Provides real-time          Captures workflows
data access                 and best practices
                            
What Claude CAN do          How Claude SHOULD do it
```

**Why skills matter for MCP users:**
- Without skills: 연결만 하고 뭐 할지 모름, 매번 처음부터 시작, 일관성 없음
- With skills: 사전 빌드된 워크플로우 자동 활성화, 일관된 도구 사용, 모범 사례 내장

### Chapter 2: Planning and Design (p.7-13)

**3 Use Case Categories:**

| Category | Purpose | Real Example |
|----------|---------|--------------|
| 1. Document & Asset Creation | 문서, 프리젠테이션, 코드 생성 | frontend-design skill |
| 2. Workflow Automation | 다단계 프로세스, MCP 서버 조정 | skill-creator skill |
| 3. MCP Enhancement | MCP에 워크플로우 가이드 추가 | sentry-code-review skill |

**Success Criteria Metrics:**
- **Quantitative**: 90% trigger rate, X tool calls, 0 failed API calls
- **Qualitative**: No user prompting, workflows complete without correction, consistent results

**YAML Frontmatter (Most Important Part!):**
```yaml
---
name: your-skill-name
description: What it does. Use when user asks to [specific phrases].
---
```

**Critical Rules:**
- kebab-case only
- No README.md inside skill folder
- description: 1024자 이하, XML 태그 금지

**Good vs Bad Description Examples:**
```yaml
# ✅ Good - specific and actionable
description: Analyzes Figma design files and generates developer handoff documentation. 
  Use when user uploads .fig files, asks for "design specs", "component documentation", 
  or "design-to-code handoff".

# ❌ Bad - too vague
description: Helps with projects.

# ❌ Bad - missing triggers
description: Creates sophisticated multi-page documentation systems.

# ❌ Bad - too technical, no user triggers
description: Implements the Project entity model with hierarchical relationships.
```

**Recommended SKILL.md Structure:**
```markdown
---
name: your-skill
description: [...]
---

# Your Skill Name

## Instructions

### Step 1: [First Major Step]
Clear explanation of what happens.

Example:
```bash
python scripts/fetch_data.py --project-id PROJECT_ID
```
Expected output: [describe what success looks like]

## Examples

### Example 1: [common scenario]
User says: "..."
Actions:
1. ...
2. ...
Result: ...

## Troubleshooting

### Error: [Common error message]
Cause: [Why it happens]
Solution: [How to fix]
```

### Chapter 3: Testing and Iteration (p.14-17)

**3 Levels of Testing:**
1. **Manual testing in Claude.ai** - Fast iteration, no setup
2. **Scripted testing in Claude Code** - Automate test cases
3. **Programmatic testing via API** - Systematic evaluation

**Pro Tip**: Iterate on a single task until Claude succeeds, then expand

**Testing Areas:**
1. **Triggering tests**: Obvious tasks, paraphrased requests, unrelated topics
2. **Functional tests**: Valid outputs, API success, error handling, edge cases
3. **Performance comparison**: Baseline vs with skill

**Iteration Signals:**

| Issue | Signal | Solution |
|-------|--------|----------|
| Undertriggering | Skill doesn't load when it should | Add keywords to description |
| Overtriggering | Loads for irrelevant queries | Add negative triggers, be more specific |
| Execution issues | Inconsistent results, API failures | Improve instructions, add error handling |

**Using skill-creator skill:**
- 15-30분만에 skill 생성 가능
- 자연어 설명에서 SKILL.md 생성
- 일반적인 문제 플래그 (모호한 description, 누락된 트리거)

### Chapter 4: Distribution and Sharing (p.18-19)

**Current Distribution Model (Jan 2026):**

Individual users:
1. Download skill folder
2. Zip (if needed)
3. Upload to Claude.ai or place in Claude Code directory

Organization-level:
- Admins deploy workspace-wide
- Automatic updates
- Centralized management

**Open Standard:**
Agent Skills는 MCP처럼 오픈 스탠다드 — 같은 skill이 Claude나 다른 AI 플랫폼에서 모두 작동

**API Usage:**
- `/v1/skills` endpoint for management
- `container.skills` parameter in Messages API
- Requires Code Execution Tool beta

### Chapter 5: Patterns and Troubleshooting (p.21-27)

**Pattern 1: One-shot skill activation**
- Trigger → Execute → Complete
- No back-and-forth needed

**Pattern 2: Multi-turn workflows**
- Validation gates between steps
- User confirmation checkpoints

**Pattern 3: Conditional branching**
- If X then do Y
- Error handling paths

**Troubleshooting Guide:**

| Problem | Likely Cause | Solution |
|---------|--------------|----------|
| Skill not triggering | Weak description | Add trigger phrases, keywords |
| Skill triggers too much | Vague triggers | Add negative examples, be specific |
| Inconsistent outputs | Ambiguous instructions | Add examples, clarify steps |
| API failures | Missing error handling | Add retry logic, validation |

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-13 | - | Created from full PDF extraction (33 pages, 35,766 chars) |

---

## 🔗 Related Topics
- MCP (Model Context Protocol)
- OpenClaw Skills
- Claude Code
- LangGraph Agents
- Skill-Creator Skill (for building skills)

---

*Last Updated: 2026-02-13*
*PDF Extracted: 33 pages, 35,766 characters*
