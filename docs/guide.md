# Skydive Handoff 使用指南

[English](guide.en.md) | **简体中文**

[中文首页](../README.zh-CN.md) · [Excel 示例](excel.zh-CN.md) · [下载练习页](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html) · [下载 Skill](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip) · [实测记录](verification.md)

想先看看效果，可以[练习两轮](#交接练习)。已有方案时，直接从[原对话出卡](#从原对话出卡)。经常使用再[安装 Skill](#安装-skill)。

## 交接练习

下载 `handoff.html`，用浏览器打开。单个文件就能运行，不需要安装依赖、启动服务或提供 API 密钥。

1. 打开「交接练习」，将海报标题改成「云上见」。也可以点「复制口令」，唤起 Skydive 后粘贴并发令。保持练习页可见。
2. 找不到「海蓝」时，保留「暖橙」。查看 Skydive 留下的草稿。自己练习时可点「根据画面填示例」。
3. 点击「核对并看模拟新卡」。第二轮只选「靛蓝」，保留标题，填写回报并验收。用 Skydive 时要为第二轮重新发令。

页面用预设的新卡模拟原对话的回复。它会核对标题、配色、回报编号和轮次。回报里说的内容是否准确，需要你来判断。

![第一轮的练习画面](demo.png)

<details>
<summary>查看第二轮的练习画面</summary>

![第二轮保留标题，只把配色改为靛蓝](continue.png)

</details>

## 从原对话出卡

在 ChatGPT 或 Codex 里定好方案后，可以直接用[首页的简短提示词](../README.zh-CN.md#快速开始)，让 Skydive 只在屏幕上显示回报。

如果需要完整提示词，打开离线页的「日常使用」，点「复制原对话提示词」，发到刚才的对话。也可直接使用[完整提示词](../prompts/planner.txt)。已安装 Skill 时，只需提及它并说明要求。

```text
用 $skydive-handoff
整理刚才的方案。
让 Skydive 先说明按钮，
再慢慢演示。遇阻就停。
不要保存。回报只在
屏幕上显示，别在聊天框
或终端里输入。
```

上面的示例要求只在屏幕上显示回报。Skill 和仓库里的完整提示词默认会让 Skydive 尝试在原对话的空输入框里起草回报，这种方式尚未实测。使用终端时，请明确要求只在屏幕上显示回报。

检查这张卡的应用、对象、已完成部分、本轮动作和停点。窗口或工作表容易混淆时，补上名称。较长任务分成多轮。

## 让 Skydive 演示

保持整张卡可见。用 ChatGPT 桌面应用侧栏的 Skydive 或自己设置的快捷键唤起它。Mac 默认是 <kbd>Control</kbd> + <kbd>空格</kbd>。按官方提示完成所需的屏幕和操作授权。文字模式无需麦克风。

可以这样发令，把示例编号和轮次换成卡上的实际值。

> 接力 4827 R1，按屏幕上这张卡边做边教。遇阻请停下来，把进度和问题显示给我，别往其他输入框里写。

如果它没找到卡，先把窗口移到前台，再说清应用和窗口名。想看清每一步，可将动作速度调为 **Deliberate**。

<details>
<summary>可选设置 · 让口令更短</summary>

把[可选指令](../prompts/skydive.txt)追加到 Skydive 设置的 **Custom instructions**，保留已有偏好。默认示例会要求它尝试填写原对话草稿。如果只想屏显回报，可以把第二段替换成「只在屏幕显示编号、轮次、已做事项、现状和问题，不在其他应用输入回报，等我再次发令」。

设置后可以试着只说「接力 4827 R1」。这些都是自然语言约定，模型仍可能误读或偏离。

</details>

## 核对回报并继续

推荐先使用已实测的浏览器草稿。它适合不能直接填写聊天框的情况，也适合在终端使用 Codex 的人。

1. 打开离线页的「日常使用」。在「整理回报」填四位任务号和轮次数字。每次换卡先清空上轮内容。
2. 点「复制回报口令」，交给 Skydive。让它填写已做、现状和问题，也可以自己填。
3. 核对预览，点「复制回报」，粘贴到原对话。如果浏览器拒绝复制，按提示手动复制选中文本。
4. 检查目标对话和内容，确认没有敏感信息再发送。若原对话需要你做选择，先答复。核对同编号的新一轮卡，再向 Skydive 发令。

例如，做表格时收到的回报可能是这样。

> 接力回报 4827 R1｜受阻｜已选中 A1:B5｜当前在春季表的图表菜单｜只有二维条形图，是否可用？

**真实聊天框直接回填尚未验证。** 如果要尝试，请确认同一张卡和空聊天框都清晰可见，要求只写一行草稿，不按回车、不发送。看不清位置、已有草稿或可能执行命令时，只让它在屏幕显示回报。不要用旧卡重试可能已生效的提交。

## 随时接管

可以边看边说「先别点，告诉我为什么选这个」。需要停止当前任务时点 Skydive 的 **Stop**。移动鼠标或打字可能只会暂时打断，关闭浮窗也可能只是最小化。接管后，把自己改动过的部分写进回报。暂停后要明确要求继续。[官方操作与停止说明](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)

## 安装 Skill

### Codex

[下载 ZIP](https://github.com/zyfan666/skydive-handoff/releases/latest/download/skydive-handoff.zip) 并解压，把 `skydive-handoff` 文件夹放进个人目录 `~/.agents/skills/` 或项目目录 `.agents/skills/`。确认文件夹内直接包含 `SKILL.md`。在 CLI 或 IDE 中用 `$skydive-handoff` 提及。

如果已克隆仓库，可从仓库根目录运行以下命令首次安装到个人 Codex。已有同名文件或目录时命令会停止，避免覆盖。

```sh
name=skydive-handoff
dir=~/.agents/skills
mkdir -p "$dir" &&
mkdir "$dir/$name" &&
cp -R \
  "skills/$name/." \
  "$dir/$name/"
```

看不到技能时重启客户端再查找。卸载时移走刚才添加的目录即可。[查看源码](../skills/skydive-handoff/SKILL.md) · [官方技能指南](https://learn.chatgpt.com/docs/build-skills)

### ChatGPT

若有 Skills 入口，在 Add 菜单选择从电脑上传，选择未解压的 `skydive-handoff.zip`。安装后用 `@` 查找「Skydive 接力卡」。桌面与网页端入口和上传权限取决于账号与工作区。没有入口时可使用[原对话提示词](../prompts/planner.txt)。[ChatGPT 安装与权限](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## 能力边界与隐私

- Skill 只指导当前对话出卡和续卡。它不会自动找到别的对话、导出聊天记录、唤起 Skydive、监听进度、提交消息或后台恢复任务。任务号只辅助人眼核对，不能验证身份。
- 练习页没有网络请求、外部资源、持久存储或后台进程。它不读剪贴板，复制按钮会覆盖系统剪贴板。刷新会丢失页面草稿。浏览器、系统剪贴板同步和其他应用仍可能保留数据。
- ChatGPT、Codex 与 Skydive 各自受服务设置、用量和系统权限约束。使用 Skydive 时屏幕内容可能被处理，先隐藏无关窗口。不要在卡或回报里放凭证和私人数据。涉及发送、付款、覆盖、删除、授权或登录时请亲自接管。
- 独立开源项目，与 OpenAI 无隶属关系。设计依据、实测范围及复现方法见[验证记录](verification.md)。

## 开发与反馈

在装有 Chrome 及 [uv](https://docs.astral.sh/uv/) 的电脑上运行 `uv run --with playwright python tests/test_page.py -v`。测试使用隔离的无头浏览器，不会调用 Skydive。改动提示词时同步更新 HTML 内的只读文本，测试会比较两者。反馈问题时请用虚构数据，移除会话链接、截图中的账号信息和本机路径。
