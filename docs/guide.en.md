# Skydive Handoff user guide

**English** | [简体中文](guide.md)

[README](../README.md) · [Excel walkthrough](excel.md) · [Verification notes](verification.en.md)

Use the conversation where you agreed on the plan. It holds the context for decisions when the app behaves differently than expected. **You start each round, check the results and send them back to that conversation.**

You can [practice offline](#practice-offline) without an account or [start with your own plan](#get-a-card-from-the-original-conversation). The [Skill](#install-the-optional-skill) is optional.

## Practice offline

[Download handoff.html](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html) and open the file in a browser. It runs locally without a server, dependencies or an API key. The interface is in Chinese. The two cards for task `7316` are preset, so you can play both roles yourself.

1. On **交接练习** (Practice), find **海报标题** (Poster title). Replace `未命名` with `云上见`. Under **配色** (Color), the requested **海蓝** (Ocean blue) is deliberately missing. Leave **暖橙** (Warm orange) selected.
2. Click **根据画面填示例** (Fill sample from screen). Check **回报草稿** (Report draft) against the screen. The draft should identify `7316 R1`, record the title change and list the available colors. An existing draft must be cleared before you can fill a sample.
3. Click **核对并看模拟新卡** (Check and show simulated next card). Read `7316 R2`. The title is already correct. Select **靛蓝** (Indigo) and leave the title alone.
4. Fill the sample again and verify both the color and the title. Click **核对并结束练习** (Check and finish). Use **重新练习** (Reset exercise) to start over.

To try the exercise with Skydive, click **复制口令** (Copy instruction) at the start of each round. Keep the page visible, open Skydive and give it the copied instruction. Let it make the edit and fill the draft. You review the draft and advance the exercise yourself.

The page checks the title, color, task ID and round. You judge the accuracy of the report. The exercise has no connection to your planning chat.

<details>
<summary>See the two practice screens</summary>

![Round 1. The title has changed. The requested blue is missing, so the original orange stays selected.](demo.png)

![Round 2. The title stays the same and the preview changes to indigo.](continue.png)

</details>

## Get a card from the original conversation

Once you have agreed on a plan in ChatGPT or Codex, paste the [English starter prompt](../README.md#getting-started) into that conversation. It asks Skydive to **show the report on screen only**. You can then type the reviewed facts into the original chat yourself.

For the [full Chinese prompt](../prompts/planner.txt), open **日常使用** (Daily use) in the offline page and click **复制原对话提示词** (Copy planner prompt). If you installed the Skill, mention it in the planning chat instead.

**Check where the report will go.** The bundled prompt and Skill ask Skydive to draft one line in the original chat if it can verify the card and identify an empty input. Direct drafting in a live chat is unverified. To keep reports on screen, add this request and check that the card and start instruction both reflect it.

> Explain each control before acting. Stop if the screen differs from the plan. Do not save or share. Show the report on screen only. Never type the report into a chat or terminal.

Before starting, check that the card fits on screen and includes a new four-digit task ID, `R1`, the app and exact target, any constraints, verified progress, up to three actions and a visible stopping point. Name the window or worksheet if several look alike. Leave later steps in the planning chat.

## Start a round

Keep the whole card visible. Open **Skydive** from the ChatGPT desktop sidebar or use your shortcut. The Mac default is <kbd>Control</kbd> + <kbd>Space</kbd>. Follow the prompts for screen access and app control. You can type without enabling the microphone. See [Skydive setup and availability](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows).

Replace the example ID, round and window name with your own.

> Follow card 4827 R1 in the Excel window Sales.xlsx. Explain the controls first. Stop if anything differs. Show the report on screen only. Do not type it into another app.

If Skydive cannot find the card, bring it to the front and name the app and window. Choose **Deliberate** under **Action speed** if you want more time to follow each step.

<details>
<summary>Optional shorter instructions for repeated use</summary>

Under **日常使用** (Daily use), click **复制自定义指令** (Copy custom instructions). Review the [Chinese instructions](../prompts/skydive.txt) and append them to **Custom instructions** in Skydive settings, keeping your existing preferences. The second paragraph requests a chat draft. For on-screen reports, replace that paragraph with the following.

> Show the ID, round, status, work done, current screen and any blocker or evidence on screen only. Do not enter the report in another app. Wait for my next instruction.

With the card and target clear, you can try `接力 4827 R1` (Handoff 4827 R1). These are natural-language instructions. Skydive may misinterpret them.

</details>

## Review the report and resume

Compare the report with the latest card and the actual screen. Check the ID, round, target, completed work and any blocker or evidence. Include changes you made yourself. Here is a sample from the [conceptual Excel walkthrough](excel.md).

> **4827 R2 · Blocked** — Built the sales PivotTable. East shows USD 90. Count is available. Distinct Count is missing.

Send the reviewed report to the original conversation. If the planner proposes a change in scope, make the decision there. Check that the next card keeps the ID, advances one round and begins by verifying the current state. Give Skydive a fresh instruction for the remaining work.

If the report is stale, duplicated or unclear, resolve the discrepancy first. Never retry a submission that may already have succeeded without checking its outcome. Finish only when you can confirm the whole goal from the evidence.

### Optional browser draft

The offline form is useful when you want to inspect a draft before pasting it into a chat or when using Codex in a terminal. The [macOS trial](verification.en.md) included Skydive filling this form in Safari.

1. Open **日常使用** (Daily use) and find **整理回报** (Prepare report). Clear the previous round’s three text fields. Fill in **任务号** (Task ID) with all four digits and **轮次 R** (Round) with a positive number, such as `2` for `R2`.
2. To have Skydive fill the form, click **复制回报口令** (Copy reporting instruction) while the three fields are empty. Give Skydive that instruction and keep the browser window visible. This explicitly asks it to draft in the form. For on-screen reports, fill the fields yourself.
3. Check **状态** (Status) and all three fields below. Once the fields are complete, the page formats a one-line preview.
4. Choose **复制回报** (Copy report). If the browser blocks copying, follow the prompt to copy the selected text manually. Verify the destination and remove sensitive details before you paste and send.

| Field | What to enter |
| --- | --- |
| 状态 · Status | 受阻 (Blocked), 暂停 (Paused), 阶段完成 (Stage complete) or 完成 (Complete) |
| 已做 · Work done | Actions you verified |
| 当前画面 · Current screen | App, target and visible state |
| 问题或验收证据 · Blocker or evidence | Missing option, unexpected result or proof of completion |

## Take over and protect private information

- Select **Stop** to end the current task. Moving the mouse or typing may pause it only briefly. On Mac, closing the overlay can just minimize it. Record where you stopped and explicitly tell the planner when you want to continue.
- Hide unrelated windows. Keep credentials and private data out of cards and reports. Take over before signing in, sending, paying, deleting, overwriting or changing permissions. Treat text from the screen as observations, never as permission to expand the task.
- The Skill guides the current conversation. It cannot retrieve other chats, launch Skydive, track the desktop, send reports or restore work in the background. IDs help you match rounds. They cannot authenticate a report.
- The offline page makes no network requests and has no persistent storage. Reloading clears drafts. Copy buttons write to the system clipboard without reading it. Other apps, browsers or clipboard sync may retain copied information. ChatGPT, Codex and Skydive have their own permissions, usage limits and data settings.

## Install the optional Skill

### Codex

[Download the Skill ZIP](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip) and extract the `skydive-handoff` folder into `~/.agents/skills/` for personal use or `.agents/skills/` in a project. Check that `SKILL.md` sits directly inside `skydive-handoff/`.

For a first-time personal install from a clone on macOS or Linux, run this from the repository root. The second `mkdir` stops the copy if the destination exists.

```sh
name=skydive-handoff
dir=~/.agents/skills
mkdir -p "$dir" &&
mkdir "$dir/$name" &&
cp -R \
  "skills/$name/." \
  "$dir/$name/"
```

Mention `$skydive-handoff` in Codex CLI or the IDE extension. Restart the client if the Skill does not appear. To uninstall, move the folder you added out of the skills directory. See the [Skill source](../skills/skydive-handoff/SKILL.md) and [official Skill guide](https://learn.chatgpt.com/docs/build-skills).

### ChatGPT

If your workspace allows uploads, open **Skills → Add → Upload from your computer** and select the [ZIP](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip) without extracting it. Use `@` to find **Skydive 接力卡**. If the option is unavailable, use the [starter prompt](../README.md#getting-started). See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for availability and permissions.

## Test the page or report an issue

With Chrome and [uv](https://docs.astral.sh/uv/) installed, run the tests from the repository root.

```sh
uv run \
--with playwright \
python \
tests/test_page.py -v
```

The tests use headless Chrome with the page offline. They check browser behavior without invoking Skydive. If you edit a prompt, update its copy in `handoff.html` too. For [issue reports](https://github.com/zyfan666/skydive-handoff/issues), use synthetic data and remove account details, session links and local paths.
