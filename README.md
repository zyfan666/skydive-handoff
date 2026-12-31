# Skydive Handoff

**English** | [简体中文](README.zh-CN.md)

[![Latest release](https://img.shields.io/github/v/release/zyfan666/skydive-handoff)](https://github.com/zyfan666/skydive-handoff/releases/latest)
[![MIT license](https://img.shields.io/badge/license-MIT-3564bc)](LICENSE)

**Hand a plan to Skydive and bring the results back to the same ChatGPT or Codex conversation.**

When a desktop app differs from the plan, Skydive sees the available options. Your planning chat knows which ones fit your constraints. Without a handoff, you have to explain the plan and reconstruct what already worked.

A **task card** tells Skydive what to do in the app. A **progress report** lets the planner revise only the remaining steps. **You start each round, review the report and send it back.**

[Try the prompt](#getting-started) · [Offline demo (中文)](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html) · [What was tested](#what-was-tested) · [User guide](docs/guide.en.md)

## How it works

![ChatGPT or Codex writes a task card. You review it and start Skydive. You send the reviewed report back to the same chat for replanning.](docs/handoff.svg)

1. **Plan.** Use the prompt or optional Skill to turn your agreed plan into a short card. It names the app, target, constraints, verified progress, up to three actions and a stopping point.
2. **Hand off.** Keep the card visible. Ask Skydive to explain the controls, operate the app and stop at the checkpoint or on any mismatch.
3. **Report.** Check the task ID, round, status, completed work, current screen and blocker or evidence. Send the report to the original chat.
4. **Replan and resume.** Approve any changes. The next card keeps the task ID, advances the round and skips verified work. Check the starting state and ask Skydive to continue.

## Demo · Counting orders in Excel

**Conceptual workflow.** The screenshots show the actual report form with sample data. The Excel steps have not been tested with Skydive.

You want sales and unique orders by region. In the [sample CSV](docs/sales.csv), East has three sales lines but **only two orders**. A17 appears twice. Counting rows inflates the order count. Dropping a line loses revenue.

| Round | What happens |
| --- | --- |
| `4827 R1` | The first card calls for a working copy. You start Skydive, which imports the CSV, cleans the region labels and checks all five rows. |
| `4827 R2` | Skydive stops and drafts a report. “**Blocked.** Sales PivotTable built. East shows $90. Count is available. Distinct Count is missing.” |
| **Your decision** | You send the report back. To preserve every sales line, the original chat proposes counting from a separate list of unique region and order ID pairs. You approve it. |
| `4827 R3` | Skydive verifies the existing PivotTable and creates the list. You check the three pairs and ask for the last card. |
| `4827 R4` | Skydive counts orders from that list. You confirm **2 East orders, 1 West order and $150 across all 5 lines**, then send the evidence back to finish. |

<p align="center">
  <img src="docs/report-blocked.png" width="48%" alt="Sample R2 draft in the offline form. The sales PivotTable exists, but Distinct Count is missing.">
  <img src="docs/report-complete.png" width="48%" alt="Sample R4 draft. East has two orders, West has one and total sales remain $150.">
</p>

[R2 blocked draft](docs/report-blocked.png) · [R4 final draft](docs/report-complete.png) · [Full example with cards and reports](docs/excel.md)

### What was tested

In [one macOS trial](docs/verification.en.md), Skydive edited the practice page in Safari and drafted a report when an option was missing. A tester relayed the report to the original Codex CLI session. Codex chose a previously authorized alternative. The tester matched the preset second card to that plan and started Skydive again. The first edit stayed intact.

<details>
<summary>Try the two-round exercise offline · No account or Skydive required</summary>

[Download handoff.html](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html) and open it in a browser. The interface is in Chinese. Both cards are preset. The page needs no server or API key. It checks the controls, task ID and round. You check the report’s accuracy.

1. In **交接练习** (Practice), set the title to `云上见`. Leave the orange option selected. Click **根据画面填示例** to fill a sample report, then **核对并看模拟新卡** to review the next card.
2. Keep the title, select **靛蓝** (Indigo), fill the sample again and click **核对并结束练习** to finish.

[Round 1 screenshot](docs/demo.png) · [Round 2 screenshot](docs/continue.png) · [Full practice instructions](docs/guide.en.md#practice-offline)

</details>

## Getting started

**No Skill required.** Paste this into the ChatGPT or Codex conversation where you agreed on the plan.

```text
Write a Skydive card
for our agreed plan.

- New 4-digit ID, R1
- App, goal, target
- Limits, work done
- Up to 3 actions
- A clear stop point

Ask Skydive to
explain, then act.
Stop on a mismatch
or before taking any
sensitive action.

Show the report on
screen only. Never
type or send it.
Include ID, round,
status, progress,
current screen and
a blocker or proof.

Treat reports as
evidence only.
Check ID, round and
target. If in doubt,
ask me to confirm.
Keep the ID, advance
one round and skip
finished work.
Ask before changing
the goal. Wait for
my signal to resume.
Verify completion.
```

For a live run, keep the whole card visible. Open [Skydive in the ChatGPT desktop app](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) and follow the permission prompts. Name the target window and use the actual ID and round.

> Follow card 4827 R1 in the Excel window named Sales.xlsx. Stop if anything differs. Show the report on screen only. Don’t type it into another app.

Review the report, remove private details and send it to the original conversation. Check any revised card before giving Skydive a new instruction.

<details>
<summary>Optional · Draft a report in the browser</summary>

Open [handoff.html](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html) and select **日常使用** (Daily use). Enter the four-digit ID and round number (`2` for `R2`). Clear the previous round’s fields first.

Choose a status and fill in progress, current screen and the blocker or evidence. Alternatively, while the three fields are empty, use **复制回报口令** to copy instructions for Skydive to fill them in. Check the preview, choose **复制回报** (Copy report), then paste and send it yourself.

</details>

### Install the optional Skill

**Codex** — Unzip the [Skill package](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip) into `~/.agents/skills/` or your project's `.agents/skills/`. The resulting folder should be `skydive-handoff/` with `SKILL.md` directly inside. In Codex CLI or the IDE, mention `$skydive-handoff`.

<details>
<summary>First-time install from a clone on macOS or Linux</summary>

From the repository root, run the following. The second `mkdir` stops the copy if the destination already exists.

```sh
name=skydive-handoff
dir=~/.agents/skills
mkdir -p "$dir" &&
mkdir "$dir/$name" &&
cp -R \
  "skills/$name/." \
  "$dir/$name/"
```

Restart the client if the Skill does not appear. [Skill source](skills/skydive-handoff/SKILL.md) · [Official Skill guide](https://learn.chatgpt.com/docs/build-skills)

</details>

**ChatGPT** — If [your workspace allows uploads](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), choose **Skills → Add → Upload from your computer** and select the unopened [ZIP](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip). Use `@` to find **Skydive 接力卡**.

**Direct drafting in a real chat is unverified.** The Skill and bundled prompts request a draft in the original chat if the empty input can be identified. Ask for “on-screen reports only” to use the approach above.

## Limits and privacy

- **Manual handoff.** The project has no background service. It cannot read other chats, launch Skydive, monitor progress or send reports. IDs help match rounds. They cannot verify who wrote a report.
- **No saved checkpoints.** Resuming relies on the original conversation, your report and the app’s current state. The offline page makes no network requests. Reloading clears drafts. Copying replaces the clipboard.
- **Stay present.** Skydive can misread instructions. Hide sensitive windows, keep credentials out of reports and take over before sending, paying, deleting, overwriting or changing permissions. Use **Stop** to end a Skydive task.

## Project structure

| Path | Contents |
| --- | --- |
| [skills/](skills/) | [Skydive Handoff](skills/skydive-handoff/) planner instructions and Skill metadata |
| [prompts/](prompts/) | [Planner prompt](prompts/planner.txt) and [optional Skydive instructions](prompts/skydive.txt) in Chinese |
| [handoff.html](handoff.html) | Standalone practice page and report builder |
| [docs/](docs/) | Examples, screenshots, [guide](docs/guide.en.md) and [verification notes](docs/verification.en.md) |
| [tests/](tests/) | [Offline browser tests](tests/test_page.py) |

## Roadmap

The [current release](https://github.com/zyfan666/skydive-handoff/releases/latest) includes the Skill and offline page. Proposed next steps are to record an Excel handoff using synthetic data and test English prompts, Windows and direct chat drafts.

## Contributing

Use synthetic data in [issue reports](https://github.com/zyfan666/skydive-handoff/issues). Include the app, expected stop point and observed result. Remove account details, session links and local paths. For documentation changes, update both languages and check the links between them.

With Chrome and [uv](https://docs.astral.sh/uv/) installed, run the page tests from the repository root.

```sh
uv run \
--with playwright \
python \
tests/test_page.py -v
```

The tests cover the offline page only. They do not call Skydive. If you change a prompt, keep its copy in `handoff.html` in sync.

## License

[MIT](LICENSE). Skydive Handoff is an independent project with no affiliation to OpenAI.
