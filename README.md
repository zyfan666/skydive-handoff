<p align="center">
  <img src="docs/cover.svg" width="100%" alt="Skydive Handoff · 接力卡。聊好的方案，不用再讲一遍。">
</p>

<p align="center">
  <strong>ChatGPT 或 Codex 把方案写成一张接力卡，Skydive 照着卡片一步步演示。</strong><br>
  遇到问题，把进度带回原对话。你确认新方案，Skydive 接着做。
</p>

<p align="center">
  <a href="https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html"><img src="docs/try.svg" alt="下载离线练习页 handoff.html" width="140"></a>&nbsp;&nbsp;
  <a href="https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip"><img src="docs/skill.svg" alt="下载 Skydive Handoff Skill" width="124"></a>
</p>

<p align="center">
  <a href="docs/guide.md">安装与使用</a>　·　<a href="docs/verification.md">实测记录</a>　·　<a href="LICENSE">MIT 许可</a>
</p>

## 在原对话里试一次

方案定好后，直接把下面这段话发给 ChatGPT 或 Codex。无需安装 Skill。

```text
把方案写成 Skydive 接力卡。
标明四位任务号，首轮 R1。
列出目标、进度、下一步和停点。
让它先讲解再演示，遇阻就停。
回报只显示在屏幕上，
注明任务号、轮次、进度和问题。
收到回报后，同号续写剩余步骤。
```

让整张卡留在屏幕上，唤起 ChatGPT 桌面端的 Skydive，对它说 **「按这张卡做给我看，遇到问题先停。」** 随时可以让它放慢速度、解释某一步，或点 **Stop** 接管。

## 下一轮只做剩下的事

比如，你让 Skydive 把海报标题改成「云上见」，再换成海蓝色。标题改好了，菜单里却没有海蓝。

<p align="center">
  <img src="docs/rounds.png" width="86%" alt="第一轮已改好标题，保留暖橙。第二轮只把配色换成靛蓝，标题不变。">
</p>

`7316 R1`　**Skydive**　标题已改好。只有暖橙、靛蓝和松绿，已停在配色菜单。

你核对回报，发回原对话，补上一句「用靛蓝，标题别动」。

`7316 R2`　**原对话**　核对标题「云上见」，只选「靛蓝」。预览变蓝后停下。

[下载练习页](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html)，双击打开就能走完这两轮。练习用的是预设回复，没有 Skydive 也能自己试。[查看完整操作步骤](docs/guide.md#交接练习)

## 哪些步骤需要你来做

**由你唤起 Skydive、核对并发送回报、确认后再次发令。** 项目不会自动读取聊天记录或监听 Skydive。

- **Mac 上已实测**　Skydive 能操作练习页，在浏览器里填写回报草稿。把回报交给同一个 Codex 会话后，它能根据进度给出新方案。
- **尚未验证**　Skydive 能否稳定地把草稿直接填进原聊天框。建议用练习页的「日常使用」整理回报，核对后复制回原对话。

[查看实测过程与限制](docs/verification.md) · [在 Codex 或 ChatGPT 安装 Skill](docs/guide.md#安装-skill) · [只用提示词](prompts/planner.txt)

Skydive Handoff 是独立开源项目，与 OpenAI 无隶属关系。
