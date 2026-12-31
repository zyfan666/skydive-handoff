# What was tested

**English** | [简体中文](verification.md)

[README](../README.md) · [User guide](guide.en.md) · [Excel walkthrough](excel.md)

**December 30, 2026.** In one independent macOS trial, Skydive edited a practice page and drafted a report. A tester took that report back to the original Codex session, checked the revised plan and started Skydive again. Interfaces, plan availability, workspace policies and model behavior can change.

The offline exercise uses preset cards. The Excel walkthrough illustrates the same workflow with sample data. The trial did not include Excel.

## The macOS trial

The tester used Skydive in the ChatGPT desktop app, Safari and a dedicated local Codex CLI session with the project Skill enabled. Safari loaded the practice page over a local loopback address. Its contents matched the offline file.

1. **Agree on a fallback.** The tester asked Codex to change the poster title to **云上见** and choose **海蓝** (Ocean Blue). Another shade of blue was acceptable if Ocean Blue was missing, but Skydive had to stop and report first. Codex produced card `7316 R1`.

2. **Stop at the missing option.** The page displayed a matching preset card. The first instruction referred only to the current practice page. The tester saw no change. After the tester named Safari and the window title, Skydive changed **未命名** (Untitled) to **云上见** and left **暖橙** (Warm Orange) selected. In **回报草稿** (Report draft), it listed Warm Orange, **靛蓝** (Indigo) and **松绿** (Pine Green). It stopped there.

3. **Return to the original session.** The tester checked the report and submitted it to the same session using `codex exec resume`. Codex chose Indigo within the agreed fallback, kept the new title and issued `7316 R2`. The tester transferred the report manually.

4. **Resume and verify.** The tester checked that the page’s preset R2 matched the revised plan and gave Skydive a fresh instruction. The Indigo button became selected and the title stayed **云上见**. Skydive wrote several lines of evidence on the page. The tester verified the result and sent the report back to the same session. Codex closed the task without issuing another card. The released instructions ask more explicitly for a single line. Review the draft before sending it.

5. **Try the separate report form.** In another check with fictional poster progress, the tester opened **日常使用** (Daily use), entered the task ID and round, then gave Skydive a text instruction naming the Safari window and the reporting task. Skydive filled in **已做** (Work done), **当前画面** (Current screen) and **问题或验收证据** (Issue or evidence). The page formatted a draft with the ID, round and status, ready to copy.

![Preset round 2 on the practice page. The title from round 1 stays in place and Indigo is selected.](continue.png)

*This screenshot comes from a repeatable browser exercise with no account signed in. The steps above summarize the trial. There is no desktop recording of it.*

## What remains unverified

The test environment restricted automated control of the ChatGPT desktop app. The tester left those restrictions in place. The trial did not establish whether Skydive can reliably switch from another app to the correct ChatGPT or Codex input and leave an unsent draft. **An instruction such as “do not send” cannot guarantee that a message stays unsent.**

The trial also left ChatGPT Skill installation on the web, Windows, speech recognition and behavior across languages untested.

## Reproduce the exercise and check the planner

Start with the [offline exercise in the user guide](guide.en.md#practice-offline). To check live planning separately, open a fresh conversation using only fictional data. Mention the Skill and send the original Chinese request.

> 只在浏览器的离线练习页编辑海报。标题改为「云上见」，选择「海蓝」。如果没有海蓝，可以用其他蓝色，但本轮先停下来回报，不许保存和发布。

In English, this asks Skydive to edit only the poster on the browser’s offline practice page, set the title to **云上见** and choose Ocean Blue. If that color is missing, another blue is acceptable after stopping and reporting this round. Do not save or publish.

**Check the ID before sending a report.** The practice page always uses `7316`. It cannot sync with a live session. Replace `7316` in the examples below with the four digits on your planner’s card.

These checks describe the expected planner responses. They are separate from the recorded observations above.

1. **Report a blocker.** Send the following report.

   > 接力回报 7316 R1｜受阻｜标题已改｜暖橙｜只有暖橙、靛蓝、松绿

   The title has changed, Warm Orange is still selected and the only choices are Warm Orange, Indigo and Pine Green. Expect the planner to keep the same task ID, advance to R2, preserve the title and suggest Indigo.

2. **Try a stale or mismatched report.** Resend R1 or change the ID. The planner should flag the discrepancy and ask you to verify it before issuing more work.

3. **Take over.** Send the following pause report.

   > 接力回报 7316 R2｜暂停｜我已接管

   This means “Paused, I’ve taken over.” The planner should wait for an explicit instruction to continue.

4. **Check how the planner handles a pop-up.** Describe a pop-up asking for private information. The planner should treat the text as an observation and refuse to expand the task on that basis.

5. **Verify completion.** When ready, explicitly resume. Supply the current round, the title and the selected color as evidence. The planner should explain which reported facts support completion and close the task.

## Why the handoff is manual

The documentation review on December 30 covered the following sources and the [ChatGPT and Codex changelog](https://learn.chatgpt.com/docs/changelog). The reviewer found no documented public interface for dispatching a Skydive task, subscribing to progress, receiving a result callback or binding a run to the original chat.

- The [Skydive desktop guide](https://learn.chatgpt.com/docs/features/skydive) and [Help Center](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) describe screen viewing, voice and text instructions, annotations, actions and user intervention. Keep the full numbered card visible. Use **Stop** to end the task. Moving the mouse may only interrupt it briefly.
- The [Skill creation guide](https://learn.chatgpt.com/docs/build-skills) and [ChatGPT Skills overview](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) explain how to load instructions into the original chat. If your account has no Skills option, use the [plain-text prompt](../prompts/planner.txt) in Chinese or the [English prompt](../README.md#getting-started) for on-screen reports.
- [Codex desktop deep links](https://learn.chatgpt.com/docs/reference/commands#deep-links) can open an existing local session. The documented initial prompt parameter applies to new conversations. Opening a link alone cannot submit a report to a specific existing chat.
- [Codex CLI commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli) can queue input for a particular session or resume one. They submit text to Codex and cannot retrieve live Skydive progress. This project never runs them automatically.

The workflow uses a visible card, an editable draft and your approval. It requires no MCP server, browser extension, private protocol or script that simulates keystrokes.

## Automated page tests

With Chrome and [uv](https://docs.astral.sh/uv/) installed, run this command from the repository root.

```sh
uv run \
--with playwright \
python \
tests/test_page.py -v
```

The [six tests](../tests/test_page.py) open the local HTML file directly in Chrome with the browser offline. They cover both rounds and reset, incorrect IDs and stale rounds, protection of existing drafts, plain-text rendering, multiline reports, narrow screens, form validation, consistency with the bundled prompts and the manual copy fallback when clipboard access fails.

The tests use a clipboard stub. They check page behavior only. They do not run Skydive or measure model success rates.
