# 上下文管理三板斧

语言：[English](README.md) | [中文](README.zh-CN.md)

> 一个 Codex skill，用“上下文摘要、结构化记忆、主动澄清”稳定长对话和多轮 AI 工作。

长时间使用 AI Agent 时，真正容易失控的不是模型不会做事，而是上下文越来越乱：

- 当前目标被旧目标覆盖；
- 决策和假设混在一起；
- 已验证和未验证的内容分不清；
- 下一轮 AI 接不上上一轮；
- 关键信息缺失时，AI 开始猜。

上下文管理三板斧把这些问题拆成三个动作：先压缩，再结构化，最后在关键缺口处主动澄清。

## 这是什么

这是一个面向 AI coding agent 的本地 skill。

它不提供数据库、不启动后台服务、不加入遥测，也不调用外部 API。它只提供一套轻量、可复用的上下文管理流程，帮助 AI 在长任务中保存目标、状态、决策、约束、产物、开放问题和下一步。

## 适合谁

适合这些场景：

- 产品经理使用 AI Agent 跟进一段较长的开发任务；
- 一人公司或独立开发者在多个 chat 之间切换；
- 开发者需要给下一个 AI Agent 准备交接上下文；
- 团队想要轻量项目记忆，但不想引入复杂系统；
- 你希望 AI 在缺少关键信息时先问清楚，而不是直接猜。

## 三板斧

| 动作 | 解决什么问题 | 常见输出 |
| --- | --- | --- |
| 上下文摘要 | 降低 token 占用，保留当前任务核心状态 | 目标、当前状态、已做决策、约束、阻塞、下一步 |
| 结构化记忆 | 让重要事实可检索、可更新、可交接 | 决策、约束、产物、检查结果、开放问题 |
| 主动澄清 | 避免 AI 幻觉式补全需求或做危险假设 | 1 到 3 个具体问题，必要时给出安全默认假设 |

## 30 秒示例

用户输入：

```text
请用上下文管理三板斧给 TutorFlow 原型准备交接。
AI 修改了课程规划器并说已经完成，但我不确定验证到了哪一步。
```

期望输出风格：

```markdown
**Context**
- Goal: 为 TutorFlow 课程规划器原型准备交接。
- Current state: AI 声称已经修改课程规划器。
- Decisions: 在看到运行结果或截图前，不把“完成”当成已验证。
- Constraints: 交接内容要短，下一轮能直接接上。
- Open questions: 运行了什么命令？是否在浏览器里测试过？
- Next action: 先要求验证证据，再继续加功能。
```

## 不安装也能试

把下面这段话复制给你的 AI coding 工具：

```text
请扮演“上下文管理三板斧”。
请总结当前任务上下文，抽取结构化记忆，并只提出继续前必须澄清的问题。

对话或项目记录：
[粘贴内容]
```

## 安装方式

克隆或下载本仓库，然后把 `context-management-triad/` 目录复制到你的 AI Agent 本地 skills 目录。

对于 Codex 风格的本地 skill，常见目标目录是：

```text
~/.codex/skills/context-management-triad/
```

复制完成后，重新开启一个 agent session，并要求它使用 `$context-management-triad`。

## Demo 截图

这个公开 demo 只使用虚构项目内容：

![上下文管理三板斧 demo](demo/context-management-triad-demo.svg)

## 让 AI Agent 帮你安装

```text
请从这个仓库安装 Context Management Triad 本地 Skill：
https://github.com/happiness9527/context-management-triad-skill

请保持 skill 目录名为 context-management-triad。
安装完成后告诉我 SKILL.md 被放在哪里。
```

## 本地检查

在仓库根目录运行：

```bash
python3 context-management-triad/scripts/doctor.py
python3 -m py_compile context-management-triad/scripts/*.py
git diff --check
```

如果你本机有 Codex skill creator 的校验脚本，也可以运行：

```bash
python3 /path/to/quick_validate.py context-management-triad
```

## 示例

- [会话交接示例](context-management-triad/examples/session-handoff-example.md)
- [主动澄清示例](context-management-triad/examples/proactive-clarification-example.md)
- [结构化记忆示例](context-management-triad/examples/structured-memory-example.md)

所有示例都使用虚构项目和虚构信息。

## 文档

- [安装指南](docs/install.md)
- [工作原理](docs/how-it-works.md)
- [使用场景](docs/use-cases.md)
- [路线图](docs/roadmap.md)
- [GitHub 发布指南](docs/github-publish-guide.md)

## 它不是什么

上下文管理三板斧不是测试工具、代码审查工具，也不能替代产品判断。

它的作用是帮助 AI 管好上下文和不确定性。真正改代码或判断风险时，AI 仍然应该重新打开源文件、运行相关检查，并在关键信息缺失时先确认。

## 开源协议

MIT。详见 [LICENSE](LICENSE)。
