# Skydive Handoff · 接力卡

把在 ChatGPT 或 Codex 里定好的方案压成一屏。让 OpenAI Skydive 看着这张卡边做边教，卡住时只回报进度和问题。原对话负责改方案，你负责核对和发令。

**[下载离线练习页](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html)** · **[下载 Skill](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip)** · [实测记录](docs/verification.md) · [MIT](LICENSE)

![演示第一轮。标题已经改好，指定配色缺失，回报草稿等待核对。](docs/demo.png)

## 先试一次

下载并用浏览器打开 `handoff.html`。这个文件可以单独使用，无需安装依赖、启动服务或提供 API 密钥。

1. 打开「交接练习」。自己把海报标题改成「云上见」，或点「复制口令」，唤起 Skydive 后粘贴并发令。保持练习页可见。
2. 找不到「海蓝」时，保留「暖橙」。查看 Skydive 留下的草稿。自己练习时可点「根据画面填示例」。
3. 点击「核对并看模拟新卡」。第二轮只选「靛蓝」，保留标题，填写回报并验收。用 Skydive 时要为第二轮重新发令。

练习的下一张卡是预先写好的。页面检查标题、配色、回报编号和轮次，由你判断回报内容是否准确。[查看第二轮画面](docs/continue.png)

## 用在自己的任务上

### 1. 在讨论方案的原对话出卡

从下面三种方式选一种。无需同时安装。下载的 ZIP 仅含技能文件和许可证。手动安装时解压后放置其中的技能目录。

| 使用环境 | 做法 |
| --- | --- |
| ChatGPT 或 Codex，无需安装 | 在离线页切到「日常使用」，复制[原对话提示词](prompts/planner.txt)，发到已经讨论好方案的对话。 |
| Codex 本地 | 将 [Skill 目录](skills/skydive-handoff) 放到 `~/.agents/skills/skydive-handoff/`，或放到项目的 `.agents/skills/` 下。在 CLI 或 IDE 用 `$skydive-handoff` 提及。 |
| 有 Skills 入口的 ChatGPT | 在 Skills 的 Add 菜单选择从电脑上传，选择发布包里的 `skydive-handoff.zip`。安装后用 `@` 查找「Skydive 接力卡」。入口和上传权限取决于账号与工作区。 |

在 macOS 或 Linux 上，从仓库根目录运行以下命令即可首次安装到个人 Codex。若已存在同名文件或目录，命令会停下，避免覆盖。

```sh
dest="$HOME/.agents/skills/skydive-handoff"
mkdir -p "$HOME/.agents/skills" &&
  mkdir "$dest" &&
  cp -R skills/skydive-handoff/. "$dest/"
```

确认 `SKILL.md` 直接位于该目录内。若看不到技能，重启客户端再查找。卸载时移走刚才添加的目录即可。桌面和网页端的技能可用性可能不同。[官方技能指南](https://learn.chatgpt.com/docs/build-skills) · [ChatGPT 安装与权限](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

在定案后这样说即可，具体应用、对象和限制由当前对话提供。

> 用 $skydive-handoff 把刚才定好的方案交给 Skydive，先指出关键按钮再慢慢做。遇到分歧先停，不要保存。

如果操作对象容易混淆，补上窗口或工作表名。检查卡上只保留选定方案、已做事项、本轮动作、停点和回报要求。较长任务分成多轮。

### 2. 唤起 Skydive，让它看卡

保持整张卡可见。用 ChatGPT 桌面应用侧栏的 Skydive 或自己设置的快捷键唤起它。Mac 默认是 Control + 空格。按官方提示完成所需的屏幕和操作授权。文字模式无需麦克风。

用卡下口令发令，例如「接力 4827 R1，按屏幕上这张卡边做边教。只填一行回报草稿，不按回车，不发送。」编号和轮次以实际卡片为准。看不到卡时先把窗口移到前台，必要时点名对应窗口。

想缩短口令，可把[可选指令](prompts/skydive.txt)追加到 Skydive 设置的 **Custom instructions**，保留自己的原有偏好。之后可以试着只说「接力 4827 R1」。想看清每一步，可将动作速度调为 **Deliberate**。这些都是自然语言约定，模型仍可能误读或偏离。

### 3. 核对回报，在原对话继续

- **聊天输入框明确且为空**时，可让 Skydive 尝试起草单行回报。要亲眼看着操作，确认没有选错对话或覆盖草稿。这条路径尚未在真实聊天输入框验证。
- **想稳妥些**，尤其是使用终端时，发令时加一句「只在屏幕显示回报，不往原对话或终端输入」。需要回传时，保持 Skydive 能看到任务进度，打开离线页的「日常使用」，填四位任务号和轮次数字，点「复制回报口令」交给 Skydive。它可以在本页填写已做、现状和问题。也可以自己填。核对预览，点「复制回报」后粘贴到原对话。浏览器拒绝复制时，按提示手动复制选中文本。新一轮请清空上轮内容，避免将旧状态带到新卡。

> 接力回报 4827 R1｜受阻｜已选中 A1:B5｜当前在春季表的图表菜单｜只有二维条形图，是否可用？

确认回报准确、无敏感信息后，**由你发送**。规划端核对编号和轮次，保留已完成的工作，给出同号的 R2。若需要你做选择，先答复再取新卡。确认新卡后重新发令。不要用旧卡重试已经可能生效的提交。

### 随时接管

可以边看边说「先别点，告诉我为什么选这个」。需要停止当前任务时点 Skydive 的 **Stop**。移动鼠标或打字可能只会暂时打断，关闭浮窗也可能只是最小化。接管后把你改动的部分写进回报。暂停后要明确要求继续。[官方操作与停止说明](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)

## 能力边界与隐私

- Skill 只指导当前对话出卡和续卡。它不会自动找到别的对话、导出聊天记录、唤起 Skydive、监听进度、提交消息或后台恢复任务。任务号只辅助人眼核对，不能验证身份。
- 练习页没有网络请求、外部资源、持久存储或后台进程。它不读剪贴板，复制按钮会覆盖系统剪贴板。刷新会丢失页面草稿。浏览器、系统剪贴板同步和其他应用仍可能保留数据。
- ChatGPT、Codex 与 Skydive 各自受服务设置、用量和系统权限约束。使用 Skydive 时屏幕内容可能被处理，先隐藏无关窗口。不要在卡或回报里放凭证和私人数据。涉及发送、付款、覆盖、删除、授权或登录时请亲自接管。
- 独立开源项目，与 OpenAI 无隶属关系。设计依据、实测范围及复现方法见[验证记录](docs/verification.md)。

## 开发与反馈

在装有 Chrome 及 [uv](https://docs.astral.sh/uv/) 的电脑上运行 `uv run --with playwright python tests/test_page.py -v`。测试使用隔离的无头浏览器，不会调用 Skydive。改动提示词时同步更新 HTML 内的只读文本，测试会比较两者。反馈问题时请用虚构数据，移除会话链接、截图中的账号信息和本机路径。
