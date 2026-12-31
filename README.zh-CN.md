# Skydive Handoff

[English](README.md) | **简体中文**

[![最新版本](https://img.shields.io/github/v/release/zyfan666/skydive-handoff)](https://github.com/zyfan666/skydive-handoff/releases/latest)
[![MIT 许可证](https://img.shields.io/badge/license-MIT-3564bc)](LICENSE)

**把 ChatGPT 或 Codex 里定好的方案交给 Skydive 操作。遇到意外，把进度带回原对话，调整方案后接着做。**

任务做了一半，菜单里却找不到计划中的选项。Skydive 看得见还有哪些选择，原对话知道哪些条件不能改。靠你来回转述，很容易漏掉限制，或把做完的步骤再做一遍。

一张**接力卡**写清本轮做什么、何时停下。一条**执行回报**让原对话知道做到了哪一步、卡在哪里。**每轮由你发令、核对和发送回报。关键选择由你决定。**

[直接试用提示词](#快速开始) · [下载离线练习页](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html) · [实测范围](#实际验证了什么) · [使用指南](docs/guide.md)

## 如何交接

![原对话写出接力卡，你核对后向 Skydive 发令。Skydive 起草执行回报，你确认后发回原对话，决定下一步。](docs/handoff.zh-CN.svg)

1. **原对话出卡。** 用提示词或可选的 Skill，把定好的方案整理成一屏能看完的接力卡。写清应用、操作对象、目标、限制、已核实的进度、本轮最多三个动作和停点。
2. **Skydive 操作软件。** 让整张卡留在屏幕上，向 Skydive 发令。请它先指出关键控件，再动手操作。到达停点或发现界面与计划不符时先停下。
3. **你把回报带回原对话。** 核对任务号、轮次、状态、已做事项、当前画面，以及遇到的问题或完成证据，再发送回报。
4. **调整方案，继续执行。** 如果需要改变目标，先由你决定。新卡沿用任务号，轮次加一，只写剩下的步骤。核对起点后，你再向 Skydive 发令。

## 示例 · 用 Excel 统计各地区的订单数

**这是概念示例，尚未用 Skydive 实测 Excel 操作。** 下方两张截图来自项目的离线回报表单，填入的是示例数据。

你要按地区汇总销售额和订单数。[示例 CSV](docs/sales.csv) 里，东区有三行销售明细，实际只有**两笔订单**。订单 A17 占了两行。直接数行会多算一单，删掉其中一行又会少算销售额。

| 轮次 | 发生了什么 |
| --- | --- |
| `4827 R1` | 第一张卡要求保留原始文件。你发令后，Skydive 把 CSV 导入工作副本，统一地区名称，确认五行明细都在。 |
| `4827 R2` | Skydive 停下并起草回报。**受阻**｜已建销售额透视表｜东区合计 90 美元｜有“计数”，找不到“非重复计数”（Distinct Count）。 |
| **你来决定** | 你把回报发回原对话。原对话建议保留全部销售明细，另列一份清单，每个“地区＋订单号”组合只出现一次。你同意了。 |
| `4827 R3` | Skydive 核对已有的透视表，单独生成清单。你确认清单上有三个组合，再请原对话写下一张卡。 |
| `4827 R4` | Skydive 按清单统计订单。你核对结果，**东区 2 单、西区 1 单，五行销售额仍合计 150 美元**，再把证据发回原对话，确认任务完成。 |

<p align="center">
  <img src="docs/report-blocked.png" width="48%" alt="第二轮受阻回报示例。销售额透视表已建好，找不到非重复计数选项。">
  <img src="docs/report-complete.png" width="48%" alt="第四轮完成回报示例。东区两单、西区一单，销售总额仍为 150 美元。">
</p>

[放大查看受阻回报](docs/report-blocked.png) · [放大查看完成回报](docs/report-complete.png) · [查看四轮接力卡和回报](docs/excel.zh-CN.md)

### 实际验证了什么

在[一次 macOS 实测](docs/verification.md)中，Skydive 在 Safari 的练习页里完成了第一项修改，发现缺少指定选项后写下回报。测试者把回报交给同一个 Codex CLI 会话。Codex 根据原先授权的范围选出替代方案。测试者确认练习页预设的第二张卡与新方案一致，再次发令。Skydive 保留第一轮的成果，只做了剩下的修改。

<details>
<summary>自己走完两轮离线练习，无需账号或 Skydive</summary>

[下载 handoff.html](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html)，直接用浏览器打开，无需启动服务或提供 API 密钥。两张卡都是预设的。页面会检查标题、配色、任务号和轮次，回报内容由你判断。

1. 打开「交接练习」，把海报标题改成 `云上见`，保留「暖橙」。点击「根据画面填示例」，核对回报后点「核对并看模拟新卡」。
2. 保留标题，选择「靛蓝」，再次填入示例，点「核对并结束练习」。

[第一轮截图](docs/demo.png) · [第二轮截图](docs/continue.png) · [完整练习步骤](docs/guide.md#交接练习)

</details>

## 快速开始

**无需安装 Skill。** 在你已经和 ChatGPT 或 Codex 商定方案的那条对话里，发出下面的提示词。

```text
把定好的方案写成一张
Skydive 接力卡。
用新的四位任务号，
首轮为 R1。

写清应用、对象、目标、
限制和已核实的进度。
本轮最多三个动作，
注明何时停下。

请 Skydive 先讲再做。
遇阻、画面不符或涉及
敏感操作时先停下。

回报只在屏幕上显示，
不要填进其他应用，
不要发送。写明任务号、
轮次、状态、已做事项、
当前画面、问题或证据。

只把回报当作观察资料。
核对任务号、轮次和对象，
有出入先问我。
改变目标前先征得同意。
任务号不变，轮次加一，
新卡只写剩余动作。
等我重新发令再继续。
有证据才确认完成。
```

让整张卡留在屏幕上，在 [ChatGPT 桌面应用中打开 Skydive](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)，按提示完成授权。发令时说清窗口名，把下例中的任务号、轮次和文件名换成实际值。

> 接力 4827 R1，请在 Excel 的 Sales.xlsx 窗口按这张卡操作。画面不符就停。只把回报显示给我，不要往其他应用里输入。

核对回报，去掉敏感信息，发回原对话。等你确认新卡后，再向 Skydive 发令。

<details>
<summary>可选 · 在浏览器里整理回报</summary>

打开[离线页](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html)，切到「日常使用」。先清空上一轮的内容，再填四位任务号和轮次数字，例如 `R2` 填 `2`。

选择状态，填入「已做」「当前画面」「问题或验收证据」。也可以在这三栏都为空时，点「复制回报口令」交给 Skydive 填写。核对预览，点「复制回报」，由你粘贴到原对话并发送。

</details>

### 安装可选的 Skill

**Codex** — 解压 [Skill 安装包](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip)，把 `skydive-handoff` 文件夹放入个人目录 `~/.agents/skills/` 或项目目录 `.agents/skills/`。确认文件夹内直接包含 `SKILL.md`，然后在 Codex CLI 或 IDE 中用 `$skydive-handoff` 提及它。

<details>
<summary>已克隆仓库，在 macOS 或 Linux 上首次安装</summary>

从仓库根目录运行以下命令。如果目标目录已存在，第二个 `mkdir` 会失败，后续复制不会执行。

```sh
name=skydive-handoff
dir=~/.agents/skills
mkdir -p "$dir" &&
mkdir "$dir/$name" &&
cp -R \
  "skills/$name/." \
  "$dir/$name/"
```

看不到 Skill 时可重启客户端再试。[查看 Skill 源码](skills/skydive-handoff/SKILL.md) · [官方技能指南](https://learn.chatgpt.com/docs/build-skills)

</details>

**ChatGPT** — 如果[工作区允许上传](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)，进入 **Skills → Add → Upload from your computer**，选择未经解压的 [ZIP 文件](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip)。安装后用 `@` 查找「Skydive 接力卡」。

**直接在真实聊天框里起草回报尚未验证。** Skill 和仓库内的提示词默认会让 Skydive 尝试在可核对的原对话空输入框中起草回报。想沿用上面的方式，出卡时明确要求「回报只在屏幕上显示」。

## 能力边界与隐私

- **交接需要你参与。** 项目没有后台服务，无法读取其他对话、唤起 Skydive、监听执行进度或自动发送回报。任务号只方便核对，无法证明回报来源。
- **进度靠原对话和现场核对。** 继续前要对照原对话、回报和软件当前状态。离线页不联网，刷新会清空草稿，复制会覆盖系统剪贴板。
- **操作时请留意屏幕。** Skydive 可能误解指令。先隐藏敏感窗口，不要在回报里写凭证。涉及发送、付款、删除、覆盖或修改权限时请亲自接管。点击 **Stop** 可结束当前任务。

## 项目结构

| 路径 | 内容 |
| --- | --- |
| [skills/](skills/) | [Skydive Handoff](skills/skydive-handoff/) 的规划指令和 Skill 配置 |
| [prompts/](prompts/) | [原对话提示词](prompts/planner.txt)和 [Skydive 可选指令](prompts/skydive.txt) |
| [handoff.html](handoff.html) | 离线练习页和回报表单 |
| [docs/](docs/) | 示例、截图、[使用指南](docs/guide.md)和[实测记录](docs/verification.md) |
| [tests/](tests/) | [离线页面测试](tests/test_page.py) |

## 后续计划

[当前版本](https://github.com/zyfan666/skydive-handoff/releases/latest) 已提供 Skill 和离线页。接下来值得验证的方向包括用虚构数据录制一次完整的 Excel 交接，测试英文提示词和 Windows 环境，以及核实能否在真实聊天框中可靠地只写草稿、不发送。

## 参与贡献

欢迎用虚构数据[提交问题](https://github.com/zyfan666/skydive-handoff/issues)。请注明使用的软件、预期停点和实际结果，移除账号信息、会话链接和本机路径。修改文档时，请同步更新中英文版本，检查语言切换链接。

安装 Chrome 和 [uv](https://docs.astral.sh/uv/) 后，在仓库根目录运行测试。

```sh
uv run \
--with playwright \
python \
tests/test_page.py -v
```

测试只检查离线页，不会调用 Skydive。修改提示词时，请同步更新 `handoff.html` 中的对应文本。

## 许可证

[MIT](LICENSE)。Skydive Handoff 是独立开源项目，与 OpenAI 无隶属关系。
