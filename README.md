# prompt-create V1.0.2

**[直接下载 V1.0.2 ZIP 安装包](https://github.com/JadeYuCheng/Prompt-create-Skill/releases/download/V1.0.2/prompt-create-V1.0.2.zip)** · [查看 V1.0.2 Release 和中文版本说明](https://github.com/JadeYuCheng/Prompt-create-Skill/releases/tag/V1.0.2)

**把问题、需求或方案文件变成可以直接发给 AI Agent 的开发提示词。**

当你知道要解决什么问题，却不确定该调用哪个 Skill、第一句话怎么写时，把已有材料交给 `prompt-create`。它会优先从当前 Agent 可用的技能中选择，说明推荐理由，并写好本阶段的提示词。

> V1.0.2 仅在你明确点名或选择 `prompt-create` 时生成建议。它不会自行执行下游任务。检查提示词后，可在支持上下文的当前会话回复“确认执行第 1 条”，或复制选中的指令发送。执行时不用再点名 `prompt-create`。

[安装与调用](#安装与调用) · [第一次使用](#第一次使用) · [更多样例](#更多样例) · [常见问题](#常见问题)

## 安装与调用

### 选择安装位置

下表列出每个平台常用的安装位置。**个人安装**适合同一用户跨项目使用，**项目安装**只放在目标仓库内。两种方式选一种即可。`~` 表示用户主目录，项目路径相对于仓库根目录。平台名称链接到官方文档。

| AI Agent | 个人安装目录 | 项目安装目录 | 如何调用 |
| --- | --- | --- | --- |
| [Codex CLI / IDE 扩展](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `.agents/skills/` | 输入 `$prompt-create`，或通过 `/skills` 查找 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/prompt-create` 后接需求 |
| [TRAE CLI](https://docs.trae.cn/cli_skill?lang=zh) | `~/.trae/skills/` | `.trae/skills/` | 用 `/skills` 查看来源，输入 `/prompt-create` 调用 |
| [Cursor Agent](https://cursor.com/docs/context/skills) | `~/.cursor/skills/` | `.cursor/skills/` | 在 Agent 对话框输入 `/`，选择 `prompt-create` |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `~/.copilot/skills/` | `.github/skills/` | 输入 [`/prompt-create`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) |
| [VS Code · Copilot 会话](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `~/.copilot/skills/` | `.github/skills/` | 在[聊天输入框](https://code.visualstudio.com/docs/agent-customization/agent-skills)输入 `/`，选择该技能 |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/` | `.gemini/skills/` | 用 `/skills list` 确认发现，再用自然语言要求使用 `prompt-create` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/` | `.opencode/skills/` | 在消息中输入 `@prompt-create` 并描述任务 |
| [Devin Local](https://docs.devin.ai/desktop/devin-local/customizations) | `~/.config/devin/skills/` | `.devin/skills/` | 输入 `/prompt-create` |

### 安装整个技能目录

**用 Git 安装到个人目录**。以下命令适用于 PowerShell、Bash 和 Zsh，以 Codex 为例。其他平台把最后一个参数换成表中的个人安装目录加 `prompt-create`，例如 `"$HOME/.claude/skills/prompt-create"`。

```sh
git clone https://github.com/JadeYuCheng/Prompt-create-Skill.git "$HOME/.agents/skills/prompt-create"
```

**手动安装或随项目共享**。从仓库首页选择 **Code → Download ZIP**，解压后把直接包含 `SKILL.md` 的文件夹改名为 `prompt-create`，整体复制到表中选定的目录。项目级安装建议用此方式，避免在已有仓库中嵌套另一个 Git 仓库。

以 Claude Code 的项目安装为例，安装后的主要文件应位于以下位置。

```text
.claude/skills/prompt-create/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── android-scenes.md
│   ├── prompt-templates.md
│   ├── service-scenes.md
│   └── skill-routing.md
└── scripts/discover_skills.py
```

### 通过界面导入

- **[TRAE IDE](https://www.trae.ai/blog/trae_tutorial_0115)**。下载并解压仓库，进入 **Settings → Rule & Skills → Skills → Create**，导入 `SKILL.md`。导入后检查技能目录是否也包含 `references/` 和 `scripts/`。如果只导入了正文，请将配套目录一并复制到入口文件旁。
- **[Claude 网页端](https://support.claude.com/en/articles/12512180-use-skills-in-claude)**。将上面整理好的 `prompt-create/` 文件夹重新压成 ZIP，确保压缩包内有 `prompt-create/SKILL.md`。在 **Plugins → Add → Upload plugin** 上传并启用。旧版界面可从 **Customize → Skills** 上传。新建对话，用自然语言说明要使用 `prompt-create`。若看不到上传入口，请检查账号权限与代码执行设置。

以上路径和操作依据各平台文档整理。版本、组织策略和运行环境会影响实际可用性。使用远程工作区时，请在运行 Agent 的环境里确认技能已加载。

## 第一次使用

先新建对话，按上表找到技能。下面以 Codex 为例，其他平台替换开头的调用方式即可。不同 Agent 对自动匹配的控制方式不同。若平台提供“仅手动调用”选项，可一并开启。

```text
$prompt-create 标准版后台有客户反馈，充电宝归还后订单费用还在涨。
请只用当前 Agent 的技能，帮我写第一条只读排查提示词，同时给出点名版和自然语言版。
```

**可能得到的结果**

当前先核实归还记录与计费结果。假设会话已启用 `standard-service-change`，它适合核对标准版订单、设备上报与计费链路。可从下面两版中任选一版发送。

**点名版**

```text
$standard-service-change 请只读核对 <项目路径和运行版本> 中的 <脱敏异常订单>。
对照一笔相同计费规则的正常订单，按时间列出设备归还上报、平台接收、
订单状态、计费截止时间和结算记录。分别确认页面金额、后台应计金额
和实际扣款是否增加，指出最早出现差异的位置、证据来源和缺失材料。
先不预设停费时点，不修改文件或订单数据。
```

**自然语言版**

```text
请只读排查 <项目路径和运行版本> 中客户反馈的归还后费用上涨问题。
对照 <脱敏异常订单> 和一笔同规则正常订单，从设备归还上报、平台接收
追到订单状态、计费截止和结算。分清页面显示、后台应计和实际扣款
各有哪些变化，列出最早差异、依据和证据缺口。不要预设何时应停费，
不要改文件或订单数据。
```

发送前替换尖括号里的材料。订单、日志和截图请先脱敏，移除密钥、令牌和个人信息。示例中的下游技能需另行安装，**本仓库只提供 `prompt-create`**。没有匹配技能或无法确认点名方式时，直接使用自然语言版。

## 更多样例

默认每个阶段只给一条可复制指令。想比较两版时，可以明确要求“同时给出点名版和自然语言版”。

### 文件和链接 · 先选读取技能

以下示例任选一条，换成自己的地址或文件路径。

```text
$prompt-create Link: https://example.com/requirements
```

```text
$prompt-create File: D:\客户资料\会员月卡需求.xlsx
```

仅提供地址或路径时，先推荐适合读取网页、在线文档或文件的技能，生成只读提取提示词，等待你确认。需要先读取内容才能写出后续提示词时，请明确说“先读取这份材料，再按实际需求生成提示词”。没有合适的读取技能时，会说明可用的原生工具或需要补充的材料。

以下示例可以接在当前平台的调用标识后，也可以在界面中选中技能后直接粘贴。

### 当前阶段 · 从一句客户反馈开始

```text
App 3.2.1 在部分 Android 14 三星手机上能收到 Firebase 推送，
点击后没有反应。已经试过重装。帮我选一个排障 Skill，
生成第一条提示词，列出还要收集的日志。先不改代码。
```

单一排查目标只生成一条提示词，带上已尝试的操作和需要补充的证据。

### 指定阶段 · 用已有方案审查风险

```text
请读取 docs/会员月卡方案.md。只生成一条审查方案的提示词，
重点检查“月卡不会改变原优惠”的假设。只给自然语言版，
不重新设计方案，不进入实施。
```

文件路径需要在 Agent 可读取的范围内。如果使用网页端，可以上传文件或粘贴相关段落。同一份方案也可改为要求“整理验收清单”，得到不同的提示词。

### 自动分阶段 · 给已有后台接入新平台

```text
企业版多个平台共用后台，新平台要接入一个支付渠道。
原有平台的支付结果和数据范围必须保持不变。
App、H5 和后台需要协同开发，交付后逐项验收。
```

无需特意说“完整流程”。大型需求会按**需求分析 → 需求确认 → 需求处理任务 → 任务执行核实 → 修改影响排查 → 需求实现验收**组织，跳过已完成的环节。任务拆分和授权实施分开发送。仅确认方案不会自动开始实现。

### 交付后 · 跳过已完成的开发阶段

```text
App、H5 和后台已完成优惠券修改。我会提供三端版本表、客户验收清单
和联调记录。只生成交付审核提示词，分别核对各端差异，再按需求编号
汇总客户目标是否达成。只查已有证据，不运行测试、不修复。
```

## 如何选择 Skill

每次推荐都从当前 AI Agent 的实际能力出发，不依赖固定技能名单。比如同一台电脑同时安装了 Codex 和 Claude Code，在 Claude Code 中使用时，优先查找 Claude Code 可调用的技能。

1. 先找当前会话可直接调用、能完成所选阶段的技能。
2. 会话清单不足时，再查该 Agent 的安装位置。已安装但当前可用性未确认的技能会标明限制。
3. 前两步没有合适结果时，才按需查看本机管理器或用户提供的其他目录。可在请求中加上“只用当前平台”，跳过这一步。

更多细节见[职能选择规则](references/skill-routing.md)、[阶段模板](references/prompt-templates.md)、[Android 场景](references/android-scenes.md)和[服务端场景](references/service-scenes.md)。

## 常见问题

**为什么安装后找不到技能？**

先确认文件位于 `<技能目录>/prompt-create/SKILL.md`，中间没有多余的仓库目录。检查当前会话使用的 Agent 和工作区是否正确，再新建会话或重启客户端。Gemini CLI 也可执行 `/skills reload` 刷新。

**需要安装 Python 吗？**

一般不需要。Agent 可以直接使用会话里的技能清单和可读的说明文件。只有运行[可选的只读扫描脚本](scripts/discover_skills.py)时才需要 Python 3.10 或更高版本，无需第三方包。脚本列出候选，最终能否调用以 Agent 确认为准。

**如何更新？**

如果使用上面的 Git 命令安装到 Codex 个人目录，可执行下列命令。其他平台请替换安装路径。手动安装时先备份自己的改动，再用新版完整目录更新。

```sh
git -C "$HOME/.agents/skills/prompt-create" pull --ff-only
```
