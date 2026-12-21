# Everything of Me — 数字分身模板

[English](./README.md) | **简体中文**

> Everything is content, and readable. 把一切记录成内容，让你的 Agent 能读懂你。

这是一套从 2019 年真实运行至今的个人知识库 + 多 Agent 管理机制的开源模板。
它解决的问题：**如何让一个 AI Agent 长期、准确地认识你，并替你运营一个互联网数字分身。**

## 快速开始（两种方式）

### 方式一：丢给你的 Agent（推荐）
把这句话发给你的 AI Agent（Muse / OpenClaw / 任意能读写 GitHub 的 Agent）：

> 读这个仓库的 AGENT.md，按里面的协议帮我建立我自己的 Everything of Me 仓库，
> 访谈我、建目录、写人格文件，并定好日记与记忆同步的节奏。

### 方式二：手动
1. 点 GitHub 的 **Use this template**，创建你自己的仓库（**强烈建议私有**）
2. 读 `spec.md` 了解目录与命名规范
3. 从 `⏰diary/` 写第一篇日记，从 `🎯goal/` 写第一个目标
4. 在 `🤖agents/` 下为你的 Agent 建人格与记忆

## 隐私警告（先读）
- 日记与记忆一旦公开**不可撤回**。默认建私有仓库，公开是显式选择。
- `🔒secr/`、`🔒works/` 等私密目录已被 .gitignore 覆盖，不要移除。
- 密钥、token、内网地址**永远不进仓库**；scripts/ 里的导出与同步脚本带敏感扫描，命中自动跳过。

## 机制总览
- **内容层**：emoji 目录分类（日记/想法/目标/笔记/文章/阅读/书签…），一切皆 Markdown
- **人格层**：每个 Agent 有 SOUL / IDENTITY / AGENTS / MEMORY，视角明确区分
- **记忆层**：日常日志 `memory/日期.md` + 提炼后的 `MEMORY.md`，定期同步回仓库
- **节奏层**：晨计划 / 晚总结 / 周复盘，由 Agent 执行，人只做判断
- **协议层**：`AGENT.md` 是给 Agent 的自举协议——这是本模板的核心

## 目录
| 目录 | 用途 |
|------|------|
| ⏰diary | 日记与 TODO，每日记录 |
| 💡ideas | 产品创意与项目构思 |
| 🎯goal | 人生规划与阶段目标 |
| 📝notes | 技术与学习笔记 |
| 📖posts | 博客与对外文章 |
| 📚reads | 阅读笔记 |
| 🔖marks | 书签与收藏 |
| ❓asks | 问题与疑惑 |
| 🎗talks | 演讲与分享 |
| 🤖agents | Agent 人格与记忆 |

## 原则
1. 持续记录——想法稍纵即逝，及时记录
2. 定期整理——从碎片到系统
3. 输出驱动——以输出倒逼输入
4. 公开透明——除隐私外尽量分享（公开与否由你决定）
5. 长期主义——积累复利

## License
MIT

## 背景阅读
- [把人生托管到 GitHub：写给 Agent 时代的个人数据架构](https://zoe.im/blog/把人生托管到-github/)（中文）
- [Host your life on GitHub: a personal data architecture for the agent era](https://zoe.im/en/blog/host-your-life-on-github/)（English）
- [1 Hour Guide](https://1hour.guide)——从这套工作流里沉淀出的双语实操教程站：1 小时学会任何技能

这套机制的来历与为什么这样设计，见上面两篇。模板解决「怎么做」，文章讲「为什么」。
