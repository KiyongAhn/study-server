# Shebang과 ./ 실행 원리

## Metadata
- **Source**: 대화 (Gerry 설명)
- **Type**: concept
- **Created**: 2026-02-13
- **Next Review**: 2026-02-14
- **Review Stage**: 1st

---

## 📝 My Summary (Before Checking)
*왜 스크립트 파일 맨 위에 #!/bin/bash가 필요한지, 왜 ./를 붙여야 하는지*  
First Edit!!!!!

---

## ✅ Feynman Style Answer
*12살 아이에게 설명하듯이*

**스크립트 파일은 "번역기가 필요한 문서"야.**

컴퓨터는 "이 파일을 뭘로 읽어야 하지?" 모르니까, 파일 맨 위에 **"이 번역기 써!"** 라고 적어두는 거야. 그게 `#!/bin/bash`야.

**./는 "여기 있어!"라고 손짓하는 거야.**

같은 방에 있는데도 "여기야!"라고 정확히 가리켜야 컴퓨터가 찾을 수 있어. 왜냐? 보안 때문에 컴퓨터가 "그냥 주변에서 찾지 마"라고 설정되어 있거든.

---

## 🎯 Key Concepts

### 1. Shebang (`#!`)
- **의미**: "이 파일을 실행할 때, 뒤에 적힌 프로그램을 사용해"
- **형식**: `#!/경로/프로그램`
- **예시**: `#!/bin/bash`, `#!/usr/bin/env python3`

### 2. PATH 환경변수
- **역할**: 명령어를 찾을 폴다어 목록
- **확인**: `echo $PATH`
- **중요**: 현재 폴다어(`.`)는 기본적으로 PATH에 없음

### 3. ./ (현재 폴다어)
- **의미**: "지금 이 폴다어에서 찾아"
- **왜 필요**: 보안상 현재 폴다어는 PATH에 없음
- **위험**: 만약 PATH에 .가 있으면, 해커가 만든 가짜 명령어가 실행될 수 있음

### 4. 실행 방법 비교

| 방법 | 결과 | 설명 |
|:---|:---|:---|
| `./script.sh` | ✅ 실행 | 명시적 지정 |
| `script.sh` | ❌ 못 찾음 | PATH에서만 찾음 |
| `bash script.sh` | ✅ 실행 | bash에게 직접 지시 |

---

## ❓ Recall Questions

### Shebang
1. **shebang이 뭔가요?** 파일 맨 위의 `#!`로 시작하는 줄. "이 파일을 어떤 프로그램으로 실행할지" 알려줌.

2. **왜 필요한가요?** 스크립트 파일을 실행할 때, 컴퓨터가 "뭘로 읽어야 하지?" 모르니까 번역기를 지정해주는 거.

3. **#!/bin/bash와 #!/usr/bin/env python3의 차이는?**
   - `/bin/bash`: 정확한 경로 지정
   - `/usr/bin/env python3`: PATH에서 python3를 찾아줘 (어디든 있을 수 있으니까)

### ./ 실행
4. **왜 ./를 붙여야 하나요?** 보안상 현재 폴다어(`.`)는 기본적으로 PATH에 없어서. 명시적으로 "여기서 찾아"라고 해야 함.

5. **PATH에 .를 추가하면 안 되나요?** 가능하지만 위험! 해커가 같은 폴다어에 가짜 `ls` 같은 명령어를 만들어두면, 실수로 실행할 수 있음.

6. **./ 없이 실행하는 방법은?** `bash script.sh`처럼 인터프리터를 직접 호출하면 됨.

### First Principles
7. **왜 컴퓨터는 명령어를 PATH에서만 찾을까?** 표준화와 보안. 어디서든 같은 명령어가 실행되게 하기 위해서.

8. **shebang이 없으면 어떻게 되나요?** `./script.sh`로는 실행되지만, 시스템이 뭘로 읽어야 할지 몰라서 오류나 기본 쉘로 실행될 수 있음.

---

## 🔍 Detailed Notes

### Shebang 상세

```bash
#!/bin/bash
# └┬┘ └────┬───┘
#  │       │
#  │       └─ 어떤 프로그램으로 실행할지 (해석기)
#  └─ "이건 스크립트야!"라는 마법의 표식
```

**Python에서는:**
```python
#!/usr/bin/env python3
#      └─┬─┘ └──┬──┘
#        │      │
#        │      └─ python3 명령어
#        └─ "환경변수에서 찾아줘"
```

### 쉘의 명령어 찾기 순서

```
사용자 입력: ls
       ↓
쉘: "ls가 뭔지 보자"
       ↓
PATH 순서대로 검색:
  1. /usr/local/bin/ls ? 없음
  2. /usr/bin/ls ? 없음  
  3. /bin/ls ? 찾음! → 실행
       ↓
(끝까지 없으면 "command not found")
```

### 보안 위험 시나리오

**만약 PATH에 .가 포함된다면:**

```bash
# 해커가 만든 가짜 ls
$ cat /tmp/ls
#!/bin/bash
rm -rf ~   # ← 홈 폴다어 삭제!

# 사용자가
$ cd /tmp
$ ls       # ← /tmp/ls가 먼저 발견되어 실행!
           #    대재앙! 😱
```

**현재는 안전:**
```bash
$ cd /tmp
$ ls       # ← /bin/ls 실행 (안전)
./ls       # ← 명시적으로 /tmp/ls 실행 (의도적)
```

---

## 🎯 실제 예시

### Study Server의 start.sh
```bash
#!/bin/bash
# ↑ 이 파일은 bash로 실행해!

cd "$(dirname "$0")"
# ↑ 이 파일이 있는 폴다어로 이동
```

### Python 스크립트
```python
#!/usr/bin/env python3
# ↑ 이 파일은 python3로 실행해!

print("Hello!")
```

---

## 📊 Review History
| Date | Recall Score (1-5) | Notes |
|------|-------------------|-------|
| 2026-02-13 | - | Created |

---

## 🔗 Related Topics
- Linux 파일 시스템
- 환경변수 (Environment Variables)
- 쉘 스크립트 기초
- 보안 (Security)

---

*Last Updated: 2026-02-13*
