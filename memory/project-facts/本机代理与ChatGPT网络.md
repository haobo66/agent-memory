# 本机代理与 ChatGPT 网络（2026-12-16 验证）

- 本机使用 **Clash Verge**（`verge-mihomo` 内核）作为本地代理；系统代理（HTTP / HTTPS / SOCKS）指向 `127.0.0.1:7899`，mihomo 控制 API 在 `127.0.0.1:9099`（secret 存于本机配置，不入库）。
- 订阅为**免费聚合节点池**（约 3135 个节点），大部分不可达；同一节点的延迟 / 带宽波动很大。
- 不走代理直连 `chatgpt.com` 不通；经代理出口为台湾 / 美国等节点时可正常访问（`chatgpt.com`、`auth.openai.com` 均 200）。
- 抽测中 ChatGPT 可达的节点包括台湾节点、`US - zhuhai.uk 05`、`JP - zhuhai.uk` 等；**香港节点不适合**（OpenAI 不支持香港地区）。不要依赖 `♻️ 自动选择`，它按最低延迟选，可能选到失效节点或不支持的地区。
- ChatGPT 账号若被要求绑定海外手机号，**App 端与网页端会走同一套验证**，都必须先完成手机号验证；网络能通不等于能登进账号。
- 免费公开接码站基本不可用；付费接码平台（5SIM / SMS-Activate / SMSPool 等）可作一次性验证，但有账号风控风险。OpenAI 官方不接受 VoIP / 座机 / Google Voice 号码。
- 登录 / 验证期间不要频繁切换节点或出口 IP，容易触发风控。
- **用户偏好（2026-12-16）**：禁用香港、新加坡、台湾节点；美国、日本及其他国家节点可用。
- 排查命令示例（通过代理看出口与可达性）：
  ```bash
  curl -s -x http://127.0.0.1:7899 https://ipinfo.io/json
  curl -s -o /dev/null -w "%{http_code} %{time_total}s\n" -x http://127.0.0.1:7899 https://chatgpt.com/
  ```
