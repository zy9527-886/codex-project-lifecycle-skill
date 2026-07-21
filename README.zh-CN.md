# Codex 项目全生命周期管理 Skill

[English README](README.md)

这是一个可复用的 Codex Skill 和项目治理模板，用来把网站从产品设计、技术选型、数据库设计、前后端开发一路推进到部署上线，同时控制范围、记录进度并强制验证，避免项目失控或烂尾。

![项目目录结构](assets/project-structure.png)

## 解决什么问题

AI 辅助开发的长期项目常见问题包括：同时开工太多功能、架构被随意改动、接口和数据库文档过期、AI 未测试就声称完成、换会话后不知道做到哪里。本仓库把这些约束变成 Codex 每次都能读取的文件，并用脚本进行硬性检查。

## 仓库内容

- `SKILL.md`：Codex 可复用的项目生命周期工作流
- `templates/AGENTS.md`：项目最高级开发规则模板
- `templates/docs/`：产品、需求、架构、数据库、API、UI、部署、测试、安全和 ADR 模板
- `templates/project/`：路线图、任务看板、当前任务、每日记录、问题、变更和上线检查表
- `scripts/init_project.py`：向目标项目初始化治理文件
- `scripts/check_project_state.py`：检查缺失文件和任务状态冲突
- `scripts/calculate_progress.py`：按任务权重计算真实 MVP 进度
- `examples/`：任务和当前任务示例
- GitHub Actions 自动校验和单元测试

## 快速开始

```bash
git clone https://github.com/<your-user>/codex-project-lifecycle-skill.git
cd codex-project-lifecycle-skill
python scripts/init_project.py /你的项目路径
```

默认不会覆盖目标项目中已经存在的文件。确实需要覆盖生成文件时使用：

```bash
python scripts/init_project.py /你的项目路径 --force
```

然后对 Codex 发送：

```text
使用 codex-project-lifecycle-manager skill。
读取 AGENTS.md、project/CURRENT.md、project/TASKS.md 和相关 docs。
只处理当前唯一任务。修改任务状态前必须执行验证。
结束后更新项目状态文件，不要自动开始下一项任务。
```

## 每日推进方式

每天开始：

```text
使用 codex-project-lifecycle-manager skill，进入 DAILY_START 模式。
检查项目健康度，确定今天唯一主要目标，更新 CURRENT.md 和 DAILY.md，暂时不要编码。
```

每天结束：

```text
使用 codex-project-lifecycle-manager skill，进入 DAILY_CLOSE 模式。
停止新增功能，检查 git diff，执行测试和构建，更新全部状态文件，计算加权进度，并明确明天第一步。
```

## 执行校验

```bash
python -m unittest discover -s tests -v
python scripts/check_project_state.py examples/sample-project
python scripts/calculate_progress.py examples/media-sharing-website/example-tasks.md
```

当出现多个 `IN_PROGRESS`、必需文件缺失、`CURRENT.md` 与任务看板不一致、存在 `XL` 任务等硬错误时，状态检查脚本会返回非零退出码。

## TASKS.md 表格格式

```text
ID | 任务 | 里程碑 | 优先级 | 状态 | 规模 | 范围 | 依赖 | 验收证据
```

允许状态：`BACKLOG`、`READY`、`IN_PROGRESS`、`BLOCKED`、`REVIEW`、`DONE`、`CANCELLED`。

允许规模：`XS`、`S`、`M`、`L`。`XL` 必须继续拆分。

## 安装为 Codex Skill

将本仓库复制或软链接到当前 Codex 环境使用的 skills 目录；也可以把 `SKILL.md`、`scripts/`、`references/` 和 `templates/` 放进名为 `codex-project-lifecycle-manager` 的独立 Skill 目录。

项目特有规则写在目标项目的 `AGENTS.md`，可复用的执行流程放在 Skill 中，两者不要混在一起。

## 开源协议

MIT
