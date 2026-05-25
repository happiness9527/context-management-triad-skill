# GitHub 发布指南：发布 Context Management Triad Skill

这份指南面向不熟悉 GitHub 的产品经理。目标是把本地项目发布成一个公开 GitHub 仓库，并发布第一个版本 `v0.1.0`。

## 1. 发布前检查

请先确认仓库里没有这些内容：

- 公司内部信息
- 真实客户信息
- 真实业务项目路径
- API Key、token、密码、私钥
- 私人聊天记录
- 未经授权的截图或图片

本项目示例应只使用虚构项目，例如 `TutorFlow`、`SoloCRM`、`DemoDesk`。

可以让技术同事或 AI Agent 在项目根目录运行：

```bash
python3 context-management-triad/scripts/doctor.py
python3 -m py_compile context-management-triad/scripts/*.py
git diff --check
```

## 2. 创建 GitHub 仓库

1. 打开 [GitHub](https://github.com/) 并登录。
2. 点击右上角 `+`。
3. 选择 `New repository`。
4. Repository name 填：

```text
context-management-triad-skill
```

5. Description 建议填写：

```text
A Codex skill for keeping long AI work coherent with summaries, structured memory, and proactive clarification.
```

6. Visibility 选择 `Public`。
7. 不要勾选 `Add a README file`，因为本地项目已经有 README。
8. 不要勾选 `.gitignore` 和 `License`，因为本地项目已经准备好。
9. 点击 `Create repository`。

## 3. 上传代码

如果你不会使用命令行，可以把整个项目文件夹交给会 GitHub 的同事，让对方按页面提示上传。

如果使用命令行，在项目根目录执行下面命令。把 `YOUR_NAME` 替换成你的 GitHub 用户名：

```bash
git branch -M main
git remote add origin git@github.com:YOUR_NAME/context-management-triad-skill.git
git push -u origin main
```

如果你使用 HTTPS 地址，则 remote 可能长这样：

```bash
git remote add origin https://github.com/YOUR_NAME/context-management-triad-skill.git
```

注意：第一次 push 前，确认你真的想把这些文件公开发布。

## 4. 填写仓库描述

进入仓库首页，点击右侧 About 区域的齿轮或 `Edit`。

Description 填：

```text
A Codex skill for keeping long AI work coherent with summaries, structured memory, and proactive clarification.
```

Website 可以先留空。

## 5. 添加 Topics

Topics 可以帮助别人搜索到项目。建议添加：

```text
codex
ai-agent
skill
context-management
prompt-engineering
structured-memory
handoff
productivity
```

添加后点击保存。

## 6. 写 Release Notes

进入仓库页面右侧的 `Releases`，点击 `Create a new release`。

Tag 填：

```text
v0.1.0
```

Release title 填：

```text
v0.1.0 - Initial public release
```

Release notes 可以复制：

```markdown
## v0.1.0 - Initial public release

First public release of Context Management Triad.

### Included
- Core `context-management-triad` Codex skill
- Context summarization workflow
- Structured memory schema
- Proactive clarification rules
- English and Chinese README files
- Fictional examples for handoff, clarification, and structured memory
- Local `doctor.py` repository check
- GitHub publishing guide

### Privacy
- Examples use fictional projects only.
- No API keys, customer data, private project paths, or internal company information are included.
```

## 7. 发布 v0.1.0

确认页面上显示的 tag 是 `v0.1.0`，内容没有问题后，点击 `Publish release`。

发布完成后，你可以把仓库地址发给别人，让他们按 README 安装。

## 8. 推荐发布后检查

发布后打开仓库首页，确认：

- README.md 能正常展示；
- 中文 README 链接能打开；
- `context-management-triad/SKILL.md` 存在；
- LICENSE 显示为 MIT；
- Release 页面能看到 `v0.1.0`；
- About 里有描述和 topics。
