# 用户画像（profile）

> 同步自 OpenViking 长期记忆，整理日期 2026-12-16。

- OpenViking 是长期记忆服务，运行于 `http://127.0.0.1:1933`，支持自动召回与会话捕获。
- 已安装并修复 OpenViking 服务（0.5.9），解决系统代理 502 错误和 Ollama 上下文截断问题，积压队列已清空。
- 使用 univer-cli 处理办公文件（xlsx / csv / docx / pptx / .univer），需先运行 `npm install -g univer-cli` 并执行 `univer doctor` 检查依赖，完成后读回校验。
- 成品统一存放于 `~/DeepSeek/<项目名>/` 下，不散落在下载、桌面或工作区根目录。
- Hindsight 仅有 hindsight-docs 文档和 hindsight-api CLI，无服务端配置，不作为第二套记忆库。
- 工作流：先看自动召回 / 记忆上下文 → 用 univer-cli 处理办公文件 → 完成后用 `ov add-memory` 记下产物路径 / 口径 / 偏好。
- 已导入本地桥接 skill `office-memory-bridge`，规定 OpenViking = 长期记忆、univer-cli = 改文件、hindsight-docs = 查文档的分工。
- 详细指南位于 `~/DeepSeek/AI技能与记忆使用指南.md`（副本见本仓库 `resources/local-ai-stack.md`）。
