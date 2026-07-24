# Codex Project Manager Skill

一个轻量的软件项目管理 Skill，适用于使用 Codex、Claude Code、Cursor 等 AI 编程工具开发前后端项目。

它只使用五个 Markdown 文件：

```text
AGENTS.md
CURRENT.md
PROJECT.md
README.md
TECH.md
```

## 文件作用

- `AGENTS.md`：约束 AI 如何开发
- `CURRENT.md`：保存当前唯一任务
- `PROJECT.md`：维护前后端功能列表和完成情况
- `README.md`：介绍项目
- `TECH.md`：记录技术方案

## 安装

将整个目录复制到 Codex 的 Skills 目录，并确保目录中存在：

```text
codex-project-manager/
├─ SKILL.md
└─ templates/
```

## 使用示例

### 初始化项目

```text
使用 codex-project-manager skill 初始化当前项目。
根据我的需求填写五个模板文件，先完成设计，不要直接生成全部代码。
```

### 继续开发

```text
使用 codex-project-manager skill。
读取 AGENTS.md、CURRENT.md 和 PROJECT.md，只完成当前任务。
```

### 开发收尾

```text
使用 codex-project-manager skill 完成本次工作收尾。
运行测试和构建，更新 PROJECT.md 与 CURRENT.md，不开始下一任务。
```

## 模板来源

`templates/` 中的五个文件保持用户确认后的原始内容。
