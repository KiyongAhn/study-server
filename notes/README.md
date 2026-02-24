# 📚 Active Recall Study System

> *"Teach it simply, remember it forever."* — Feynman Technique

[![Cards](https://img.shields.io/badge/Cards-1-blue)](./reviews/)
[![Due Today](https://img.shields.io/badge/Due%20Today-1-orange)](./README.md#-todays-reviews)
[![Last Updated](https://img.shields.io/badge/Last%20Updated-2026--02--13-green)]()

---

## 🎯 Today's Reviews

| 📖 Content | 📅 Created | 🔄 Stage | ⚡ Status |
|:-----------|:-----------|:---------|:---------|
| [DevOps Deployment Stages](./reviews/2026-02-13_devops-deployment-stages.md) | Feb 13 | 1st | 📅 Due |
| [Shebang and PATH Execution](./reviews/2026-02-13_shebang-and-path-execution.md) | Feb 13 | 1st | 📅 Due |
| [Anthropic Claude Skills Guide](./reviews/2026-02-13_anthropic-claude-skills-guide.md) | Feb 13 | 1st | 📅 Due |
| [Example Card](./reviews/2026-02-13_example.md) | Feb 13 | 1st | ⏳ Pending |

---

## 📊 Statistics

| Metric | Count |
|:-------|------:|
| **Total Cards** | 4 |
| **Due Today** | 4 |
| **Mastered** | 0 |

---

## 🏷️ By Topic

### 🤖 AI/ML
- [Anthropic Claude Skills Guide](./reviews/2026-02-13_anthropic-claude-skills-guide.md) — Skill building, MCP integration, 33 pages extracted
- [Claude Office Features](./reviews/2026-02-13_claude-office-features.md) — Excel/PPT/Word editing, Deep Research

### 🐚 DevOps/Linux
- [Shebang and PATH Execution](./reviews/2026-02-13_shebang-and-path-execution.md) — Shell script basics, why ./ is needed
- [DevOps Deployment Stages](./reviews/2026-02-13_devops-deployment-stages.md) — Local → Production (Gunicorn, Nginx, Systemd)

### 🗃️ Neo4j/Graph DB
- *(empty)*

### 🔗 LangGraph
- *(empty)*

### 📋 General
- *(empty)*

---

## 🔄 Review Schedule

| Stage | Interval | Description |
|:------|:---------|:------------|
| 🆕 **1st** | 1 day | Initial learning |
| 📝 **2nd** | 3 days | First recall check |
| 🧠 **3rd** | 7 days | Consolidation |
| 💪 **4th** | 30 days | Long-term retention |
| ⭐ **Mastered** | 90 days | Maintenance review |

---

## 📝 How to Use

### 1. Add New Content
```bash
# Copy template
cp templates/card-template.md reviews/YYYY-MM-DD_title.md

# Fill in:
# - Source (URL or file path)
# - My Summary (recall BEFORE checking)
# - Feynman Style Answer (simple explanation)
# - Key Concepts & Recall Questions
```

### 2. Do Recall First
> **⚠️ Important**: Fill "My Summary" section **BEFORE** looking at the original!

This is the **active recall** part — test yourself first.

### 3. Check Your Recall
Compare your summary with:
- ✅ **Feynman Style Answer** — Did you explain it simply?
- 🎯 **Key Concepts** — Did you capture the main ideas?
- ❓ **Recall Questions** — Can you answer them?

### 4. Rate & Schedule
```markdown
## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-13 | 4/5 | Missed MCP analogy details |
```

**Score Guide:**
- ⭐⭐⭐⭐⭐ (5) — Perfect recall, explain confidently
- ⭐⭐⭐⭐ (4) — Good recall, minor gaps
- ⭐⭐⭐ (3) — Partial recall, needs review
- ⭐⭐ (2) — Poor recall, restudy needed
- ⭐ (1) — Complete blackout

### 5. Update Next Review
Based on score:
| Score | Next Review | Stage Progress |
|:------|:------------|:---------------|
| 4-5 | Next interval (+3d, +7d, +30d) | Advance |
| 3 | Same interval, retry | Stay |
| 1-2 | Reset to 1 day | Reset |

---

## 🛠️ Automation

### PDF/Text Extraction (via pdf skill)
```python
# Extract text from PDF
import pdfplumber

with pdfplumber.open("document.pdf") as pdf:
    text = "\n".join([p.extract_text() for p in pdf.pages])
```

### Auto-generate Study Card
```bash
# With summarize skill
summarize "https://example.com/article" --length long

# Then format as study card with:
# - Feynman summary
# - Key concepts
# - Recall questions
```

---

## 📁 File Structure

```
memory/study/
├── README.md              # This dashboard
├── templates/
│   └── card-template.md   # Template for new cards
└── reviews/
    ├── 2026-02-13_anthropic-claude-skills-guide.md
    └── 2026-02-13_example.md
```

---

## 🚀 Quick Links

- [Anthropic Skills Guide (Original PDF)](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf)
- [OpenClaw PDF Skill](../../skills/pdf/SKILL.md)
- [GitHub Repository](https://github.com/gerrylane600/kiyong-agent-workspace)

---

## 🧠 Study Tips

> **"The person who says he knows what he thinks but cannot express it usually does not know what he thinks."**
> — Mortimer Adler

1. **Active Recall > Re-reading**: Test yourself, don't just re-read
2. **Feynman Technique**: Explain it simply as if teaching a child
3. **Spaced Repetition**: Review at increasing intervals (1d → 3d → 7d → 30d)
4. **Interleaving**: Mix different topics in study sessions

---

*Built with ❤️ by Gerry 🧟*
*System Version: 1.0 | Last Updated: 2026-02-13*
