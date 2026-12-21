# Everything of Me — A Digital Twin Template

**English** | [简体中文](./README.zh-CN.md)

> Everything is content, and readable. Record your life as content your agents can read.

A personal knowledge base + multi-agent management template, distilled from a system that has been running daily since 2019. It solves one problem: **how to let an AI agent know you accurately over the long term — and run your digital twin for you.**

## Quick Start (two ways)

### Option 1: Hand it to your agent (recommended)
Send this to your AI agent (Muse / OpenClaw / any agent that can read and write GitHub):

> Read AGENT.md in this repo and follow the protocol: build my own "Everything of Me"
> repository — interview me, create the directory skeleton, write the personality
> files, and set up the diary & memory-sync cadence.

### Option 2: Manual
1. Click **Use this template** on GitHub to create your own repo (**private is strongly recommended**)
2. Read `spec.md` for the directory & naming conventions
3. Write your first diary entry in `⏰diary/` and your first goal in `🎯goal/`
4. Give your agent a personality and memory under `🤖agents/`

## Privacy First (read before anything else)
- A diary or memory published publicly **cannot be unpublished**. Default to a private repo; going public is an explicit choice.
- `🔒secr/`, `🔒works/` and other private directories are covered by .gitignore — do not remove them.
- Keys, tokens, and internal addresses **never enter the repo**. The export/sync scripts in `scripts/` include a sensitive-content scanner that skips matches automatically.

## How It Works
- **Content layer** — emoji-prefixed directories (diary / ideas / goals / notes / posts / reads / bookmarks…), everything is Markdown
- **Personality layer** — each agent gets SOUL / IDENTITY / AGENTS / MEMORY files, with clearly separated perspectives
- **Memory layer** — daily logs in `memory/DATE.md` + a distilled `MEMORY.md`, periodically synced back to the repo
- **Cadence layer** — morning plan / evening review / weekly retro, executed by agents; humans only make the calls
- **Protocol layer** — `AGENT.md` is the bootstrap protocol your agent reads to set everything up. The protocol is language-agnostic: your agent interviews you and writes in *your* language.

## Directories
| Directory | Purpose |
|------|------|
| ⏰diary | Diary & TODOs, daily records |
| 💡ideas | Product ideas & project concepts |
| 🎯goal | Life planning & stage goals |
| 📝notes | Tech & learning notes |
| 📖posts | Blog posts & public writing |
| 📚reads | Reading notes |
| 🔖marks | Bookmarks & collections |
| ❓asks | Questions & open threads |
| 🎗talks | Talks & sharing |
| 🤖agents | Agent personalities & memories |

## Principles
1. **Record continuously** — ideas evaporate; capture them while they're alive
2. **Organize periodically** — from fragments to systems
3. **Output-driven** — let output force input
4. **Open by default** — share everything except the private stuff (public or not is your call)
5. **Long-termism** — compounding beats intensity

## License
MIT

## Background Reading
- [把人生托管到 GitHub：写给 Agent 时代的个人数据架构](https://zoe.im/blog/把人生托管到-github/) (中文)
- [Host your life on GitHub: a personal data architecture for the agent era](https://zoe.im/en/blog/host-your-life-on-github/) (English)
- [1 Hour Guide](https://1hour.guide) — hands-on tutorials distilled from this workflow: learn anything in 1 hour (bilingual)

Where this system came from and why it is designed this way. The template answers *how*; the posts answer *why*.
