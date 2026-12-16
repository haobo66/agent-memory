# 我的 AI 技能与记忆使用指南

> 更新：2026-12-15（副本，原文位于本机 `~/DeepSeek/AI技能与记忆使用指南.md`）

## 三件套

| 名称 | 管什么 | 入口 |
|---|---|---|
| OpenViking | 长期记忆：自动召回 + 会话捕获 + 记忆检索 | `http://127.0.0.1:1933` · `ov` CLI |
| univer-cli | 办公文件：`.univer` / xlsx / csv / docx / pptx | `~/.local/bin/univer` · `~/.dsh/skills/univer-cli` |
| hindsight-docs | Hindsight 记忆系统文档（只读参考） | `~/.dsh/skills/hindsight-docs/references/` |

分工：**OpenViking 管记忆，Univer CLI 管办公文件，hindsight-docs 管 Hindsight 文档。**
另有一个本地桥接 skill `office-memory-bridge` 把三者串起来。

## 日常怎么用

- 随口说「记住：…」或问「上次…」——OpenViking 插件会自动召回并在会话结束时捕获、提取长期记忆。
- 办公文件：直接说「用 Univer 把这个 xlsx 的数据透视一下 / 改格式 / 导出」，Agent 会加载 `univer-cli`，先 `univer skills get core`，再在 worktree 里修改、读回校验。
- Hindsight 相关：直接问「Hindsight 的 retain 接口 / 部署配置」，Agent 会加载 `hindsight-docs` 去本地文档里查。
- 复杂任务开工前可以让 Agent 先 `ov find "关键词"` 看看有没有可复用经验。

## 常用命令

```bash
ov health
ov status
ov find "表格口径"
ov read "viking://..."
ov add-memory "记住：成品统一放 ~/DeepSeek/<项目名>/"
ov ls viking://

univer --version
univer doctor
univer skills list
univer skills get core
```

## 服务管理

- 两个 LaunchAgent：`com.chen.openviking`、`com.chen.ollama`（登录后自动启动）。
- 查看：`launchctl list | grep com.chen`
- 重启 OpenViking：`launchctl kickstart -k gui/$(id -u)/com.chen.openviking`
- 重启 Ollama：`launchctl kickstart -k gui/$(id -u)/com.chen.ollama`
- 日志：`~/.openviking/logs/server.out.log`、`~/.ollama/launchd.err.log`
- 配置：`~/.openviking/ov.conf`；数据：`~/.openviking/data`

本地模型（Ollama，16GB 内存推荐档）：

- Embedding：`qwen3-embedding:0.6b`
- VLM：`qwen3.5:4b`
- Query planner：`guoxuter/ov_intent_analysis_sft:v7_q8`

## 已知限制（2026-12-15 验证）

- OpenViking 的会话自动长期记忆抽取由本地 `qwen3.5:4b` 执行，旧会话的抽取仍偶发
  `memory operations parse failed (parse_error)` 重试；文档资源检索（`ov find`）已验证可用。
- 当前 DSH 进程内 MCP 连接在服务器恢复后可能仍显示 disconnected（MCP 在进程启动时建立）；
  重启 DSH 后 `mcp__openviking__*` 工具即可用，在此之前可用 `ov find` / `ov read`。
