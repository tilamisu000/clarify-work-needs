# Clarify Work Needs

一个带隐私保护的 Codex skill，用来帮助人们在开始自动化之前，先弄清楚自己真正需要 AI 助手帮什么。

它会通过一轮实用访谈，帮助用户把零散想法整理成委托地图，选出最先值得尝试的三个工作流，设计每日 check-in，并为隐私、审批和外部动作设置边界。

## 适合谁使用

当用户有这些需求时，适合使用这个 skill：

- “我想让 AI 帮我，但不知道从哪里开始。”
- “我有很多重复任务，想判断哪些能交给助手。”
- “帮我把模糊的自动化想法变成具体工作流。”
- “我想做一个每日助手循环，但不想泄露隐私。”

## 它会做什么

1. 一次只问一个问题，访谈用户的真实工作方式。
2. 建立四类委托地图：
   - 可以完全交给助手做，
   - 助手可起草或研究，但执行前需要审批，
   - 只提醒或准备上下文，
   - 风险太高，保持人工处理。
3. 只选择前三个工作流：
   - 一个今天就能得到反馈的小胜利，
   - 一个能减少重复检查的工作流，
   - 一个高杠杆决策或省时间工作流。
4. 创建简短的每日 check-in。
5. 把反复出现的工作流草拟成可复用 skill。
6. 只有在边界清楚后，才规划定时任务。
7. 对发送、发布、购买、交易、删除、改生产系统、联系人等外部动作要求明确审批。
8. 加入隐私保护：最小化收集、脱敏、持久记忆限制、外发前检查。

## 隐私保护

这个 skill 内置 privacy preflight，要求助手：

- 只收集当前任务必要的信息，
- 使用前先识别敏感数据，
- 能用占位符就不用真实隐私细节，
- 不保存未经批准或不适合长期保存的记忆，
- 任何内容要离开当前对话前，先展示 exact content 和风险，
- 发送、发布、下单、交易、删除、修改生产系统、联系他人前必须得到明确审批。

同时附带一个简单脱敏脚本：

```bash
python clarify-work-needs/scripts/redact_sensitive_text.py input.txt output.txt
```

## 安装

把 `clarify-work-needs` 文件夹复制到 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R clarify-work-needs ~/.codex/skills/
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.codex\skills"
Copy-Item -Recurse -Force .\clarify-work-needs "$env:USERPROFILE\.codex\skills\"
```

## 示例提示词

```text
Use $clarify-work-needs to interview me, clarify what I need, and choose three privacy-safe first workflows.
```

## 仓库结构

```text
clarify-work-needs/
  SKILL.md
  agents/openai.yaml
  references/workflow-prompts.md
  references/privacy-guard.md
  scripts/redact_sensitive_text.py
README.md
README.zh-CN.md
```

## English

English documentation is available in [README.md](README.md).
