# earndao_quant_opensource 🚀

## Overview (English) 🧭
This repository showcases the open portion of our quantitative research workflow, focusing on factor engineering utilities and illustrative pipelines. Several high-value components are intentionally replaced with pseudocode placeholders to protect proprietary implementations while still conveying our methodology to investors and partners.

- ✨ `util/`: Statistical helpers used across the research stack (normalisation, Sharpe ratio, date conversion, etc.).
- 📊 `factor_lib/`: Public-facing factor generators covering momentum, volatility, liquidity, plus pseudocode stubs for sensitive factors.
- 🧪 `futures/`: Demonstration scripts for combining factors, performing orthogonalisation, and visualising synthetic net value curves.
- 🤖 `model/`: Lightweight wrappers around standard ensemble models, provided without proprietary weights.
- 🧬 `gplearn_generator/`: Example of using genetic programming to search for candidate factors on synthetic data.
- 📂 `data/examples/`: Fabricated OHLCV samples that allow the demos to run without exposing production datasets.

### Confidentiality Notes (English) 🔒
- ⚠️ Certain functions intentionally raise `NotImplementedError` and are documented as pseudocode to prevent direct reuse of our competitive edge.
- 🧪 All bundled data, parameters, and outputs are synthetic; no live trading code, API credentials, or private logs are included.
- 🏗️ The codebase is for presentation only. Any real deployment must rely on the users' own data, infrastructure, and risk controls.

### EARN DAO Exclusive Links (English) 🌐
- 💎 [Asterdex referral link](https://www.asterdex.com/en/referral/517e25) — use code **aster** to earn extra points redeemable for trading fee rebates.
- 📈 [Edgex referral link](https://pro.edgex.exchange/referral/EARNDAO) — highest rebate ambassador code, accrue points for airdrop profit sharing.
- 🗞️ [Telegram: EARN DAO News](https://t.me/earn_dao_news) — a global, multi-language, fast crypto news channel for investors seeking comprehensive market coverage.
- 🎒 [Backpack referral link](https://backpack.exchange/refer/36af8bb4-ec02-4701-b8f4-ca17968d14b8) — maximise commission rebates with Backpack.
- 🪪 [Earndao asset unlock service on X](https://x.com/y1ibfqiwfy97764?s=21) — official account for asset unlock announcements.

### License (English) 📜
Released under the MIT License. Please retain the original copyright notice.

---

## 概览（中文） 🧭
本仓库展示了我们量化研究体系中可以公开的部分，重点在于因子工程工具和示例流程。为了保护具有竞争壁垒的实现，部分关键函数以伪代码形式提供，用于向投资人和合作方说明研究方法。

- ✨ `util/`：贯穿研究流程的统计工具，包括归一化、夏普率、日期转换等。
- 📊 `factor_lib/`：公开的因子构造函数，涵盖动量、波动率、流动性等主题，对敏感因子提供伪代码占位。
- 🧪 `futures/`：演示如何组合因子、做正交处理，并用合成数据可视化净值曲线。
- 🤖 `model/`：提供简化的集成模型封装，不包含任何私有化的训练权重。
- 🧬 `gplearn_generator/`：展示如何利用 gplearn 在合成数据上挖掘候选因子。
- 📂 `data/examples/`：为演示而构造的 OHLCV 数据，便于运行脚本且不会暴露真实行情。

### 保密说明（中文） 🔒
- ⚠️ 某些函数会明确抛出 `NotImplementedError`，并用伪代码描述，避免别人直接复用我们的核心策略。
- 🧪 所有附带的数据、参数和输出均为合成内容，不含实盘执行代码、API 密钥或私密日志。
- 🏗️ 此仓库仅供展示，若要实际部署，请使用自有数据和基础设施并自行承担风险控制。

### EARN DAO 专属链接（中文） 🌐
- 💎 [Asterdex 邀请链接](https://www.asterdex.com/en/referral/517e25)：使用邀请码 **aster**，赚取更多积分，积分可用于交易手续费分红。
- 📈 [Edgex 邀请链接](https://pro.edgex.exchange/referral/EARNDAO)：最高返佣大使邀请码，积累积分可参与交易空投分红。
- 🗞️ [Telegram｜EARN DAO News](https://t.me/earn_dao_news)：全球多语言、快速更新的加密货币新闻频道，更适合需要全面了解市场、做出稳健投资决策的用户。
- 🎒 [Backpack 邀请链接](https://backpack.exchange/refer/36af8bb4-ec02-4701-b8f4-ca17968d14b8)：使用邀请码获取 Backpack 最高返佣。
- 🪪 [Earndao 资产解冻服务官方 X 账号](https://x.com/y1ibfqiwfy97764?s=21)：关注资产解冻服务的官方公告。

### 许可证（中文） 📜
本项目以 MIT 许可证发布，使用时请保留原始版权声明。
