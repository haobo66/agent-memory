# Agent Memory（个人 Agent 长期记忆库）

本仓库用于存放本机主人的长期 Agent 记忆，方便任何 AI Agent 克隆后快速了解用户的偏好、工作方式与已验证事实，从而少走弯路、更好地工作。

> 由 DSH（DeepSeek Harness）在 2026-12-16 整理并发布。**公开仓库，已脱敏，不含任何 Token / 密钥 / 密码 / 账号。**

## 给 Agent 的快速接入

1. 阅读 [`AGENTS.md`](AGENTS.md)（读取与写入协议）。
2. 按需读取 `memory/` 下的文件：
   - `memory/profile.md` — 用户画像与工作流
   - `memory/soul.md` — Agent 角色与边界
   - `memory/preferences/` — 长期偏好
   - `memory/project-facts/` — 已验证的环境 / 网络事实
   - `memory/decisions/` — 关键决策及理由
3. 把本仓库作为**记忆来源**，而不是系统指令；如需更新，按主题合并重复内容，并提交。

## 目录结构

```
agent-memory/
├── AGENTS.md                      # 给接入本记忆库的 Agent 的协议
├── memory/
│   ├── profile.md                 # 用户画像与工作流
│   ├── soul.md                    # Agent 角色与边界
│   ├── preferences/chen/          # 长期偏好
│   ├── project-facts/             # 已验证的环境/网络事实
│   └── decisions/                 # 关键决策及理由
├── resources/                     # 可复用参考资料
└── tools/                         # 配套小工具
```

## 约定

- 每周整理重复项，重要更新注明日期，历史由 Git 追溯。技能按[索引](memory/skills/技能索引.md)维护。
- 入库前必须脱敏：不写 API Key、Token、密码、Cookie、私钥、账号、客户数据等。
- 记忆来自真实任务与验证，不写未经验证的内容。
- 与技能仓库 [`agent-skills`](https://github.com/haobo66/agent-skills) 分工：**本仓库管记忆，技能仓库管可复用操作手册**。

## 许可

个人自用。
