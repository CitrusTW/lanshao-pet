# 岚色浣熊和小鸟们 - DeepSeek Harness

[下载统一安装包 - Download ZIP](https://github.com/CitrusTW/lanshao-pet/raw/main/lanshao-harness.zip) - [ChatGPT 版](https://github.com/CitrusTW/lanshao-pet#readme) - [反馈问题 - Issues](https://github.com/CitrusTW/lanshao-pet/issues)

感谢 @安徒活 老师绘制的蓝色浣熊和小鸟! Artwork by @安徒活.

这是适用于 Windows 和 macOS 的非官方桌宠启动器. 它会启动本机 DeepSeek Harness Web 和一个透明悬浮窗口. 只有通过本次启动器打开的 Harness 任务会驱动桌宠. 可以和 ChatGPT Pets 同时使用.

The same ZIP works on Windows and macOS. This unofficial launcher starts a local Harness Web session and a floating pet. It follows that Harness process only. It can run alongside ChatGPT Pets. For chat.deepseek.com, use the separate [Chrome extension](https://github.com/CitrusTW/lanshao-pet/blob/main/source/deepseek/README.md).

> **复制给安装助手 - Prompt**
>
> 请按 README-DeepSeek.md 的安装 SOP 启动蓝色浣熊. 保留 ChatGPT 配置, 检查 Harness 服务和桌宠是否都已启动.
>
> Follow the installation SOP in README-DeepSeek.md. Start Blue Raccoon, verify both Harness and the pet, and leave ChatGPT settings unchanged.

## 看桌宠就知道任务进度 · Follow a task at a glance

- **工作中持续敲键盘**。启动挥手还没结束就发任务, 浣熊会立刻开始工作。任务结束且没有其他活动时回到待机。
- **工具调用看得见**。例如让助手读文件再跑测试, 调用工具时会切到 O.o 审阅, 返回后继续敲键盘。工具运行较久时, 写轮眼只闪一次, 随后循环普通审阅动画。
- **等你回答时优先提醒**。同一服务里有多个会话时, 提问工具的 LOADING 优先于普通工具的审阅和其他会话的工作动画。回答后按剩余任务恢复。
- **随时重播彩蛋**。右击选择“审阅”可从头播放, 再选一次也能重播。手动预览持续约 2.4 秒, 期间仍会记录最新任务状态。

A task interrupts the launch wave immediately. Typing loops while the agent works. Tool calls switch to review, with one flash per review sequence. Across sessions, questions take priority over ordinary tools and typing. Select Review again to restart the Easter egg. Manual previews last about 2.4 seconds, then return to the latest task state.

## 动作一览 - 9 animations, 57 frames

右击桌宠可以任选动作预览. 想看完整的旋转写轮眼, 直接选 "写轮眼". Right-click the pet to preview any animation. Choose "写轮眼" for the full spinning Sharingan.

| 预览 - Preview | 动作 - Animation | 帧数 - Frames | 怎么触发 - How to trigger |
| :---: | --- | ---: | --- |
| <img src="preview/stills/idle.png" width="76" alt="Idle"> | 待机 - Idle | 6 | 没有任务时, 三个 Z 依次冒出. The pet sleeps between tasks. |
| <img src="preview/stills/running-right.png" width="76" alt="Run right"> | 右跑 - Run right | 8 | 按住往右拖. Drag right. |
| <img src="preview/stills/running-left.png" width="76" alt="Run left"> | 左跑 - Run left | 8 | 按住往左拖. Drag left. |
| <img src="preview/stills/waving.png" width="76" alt="Wave"> | 挥手 - Wave | 4 | 启动时自动挥手, 也可以单击. Appears at launch or on click. |
| <img src="preview/stills/jumping.png" width="76" alt="Sharingan"> | 写轮眼 - Sharingan | 5 | 右击选 "写轮眼", 红色虹膜纹样旋转. Right-click and choose 写轮眼. |
| <img src="preview/stills/failed.png" width="76" alt="Error"> | 出错 - Error | 8 | Harness 报告任务错误时, 叹号弹出. An agent error triggers the startled bird. |
| <img src="preview/stills/waiting.png" width="76" alt="Waiting"> | 等待 - Waiting | 6 | 助手调用提问工具等待回答时. Appears while a question tool such as `ask_user_question` awaits input. |
| <img src="preview/stills/running.png" width="76" alt="Working"> | 工作 - Working | 6 | 发送任务后, 助手思考或输出时敲电脑. The agent is running or responding. |
| <img src="preview/stills/review.png" width="76" alt="Review"> | 审阅 - Review | 6 | 助手调用普通工具时, 例如读取文件. A regular tool call triggers O.o and the Easter egg. |

**审阅彩蛋** - 每次进入审阅先播放 5 帧 O.o (0.75 秒), 再闪现 1 帧雷霆写轮眼 (0.28 秒). 若工具仍在运行, 之后只循环小鸟和 O.o. 很快完成的工具可能赶不上开眼. 想稳定演示, 右击选 "审阅".

**Review Easter egg** - Five O.o frames lead into a single 0.28-second Sharingan flash. Longer calls continue with the ordinary bubble animation. Quick calls can finish before the flash. Right-click and choose 审阅 to see it reliably.

## 手动安装 - Manual setup

**只下载一份 ZIP.** 解压到本机独立文件夹, 保留全部文件. 根据系统双击对应的启动文件. 下载后不要直接在压缩包内运行.

**One ZIP for both systems.** Extract the whole archive to a local folder before launching. Pick the file for your system.

| 系统 - System | 启动 - Start | 运行要求 - Requirements |
| --- | --- | --- |
| Windows 10/11 x64 | `Launch.cmd` | Windows 原生终端, .NET Framework 4.8 和 Node.js 24 LTS. Native Windows, outside WSL. |
| macOS | `Launch.command` | Apple Command Line Tools. 终端运行 `xcode-select --install` 安装. |

完整模式优先使用已安装的 `dsh`. 否则需要 [Node.js 和 npm](https://nodejs.org/), 首次启动时确认 npx 安装提示. Windows 使用系统的 .NET Framework 编译窗口程序, macOS 使用 Swift. 无需另外下载桌宠素材或配置 ChatGPT.

Full mode uses installed dsh or fetches the pinned CLI with npx. Windows compiles the included C# window locally with .NET Framework. macOS runs the Swift window. Both use the same animation files.

### 从 Git 获取 - From Git

```sh
git clone https://github.com/CitrusTW/lanshao-pet.git
cd lanshao-pet
```

已有仓库时在根目录运行 `git pull --ff-only`. 然后进入 `source/harness`, 双击上表中的文件, 或使用下方命令. For an existing checkout, pull from the root, then open `source/harness`. The following commands work there or in the extracted ZIP.

| 操作 - Action | Windows PowerShell | macOS Terminal |
| --- | --- | --- |
| 启动 - Start | `.\Launch.cmd` | `zsh Launch.command` |
| 仅预览 - Preview only | `.\Launch.cmd --preview` | `zsh Launch.command --preview` |
| 自检 - Check | `.\Launch.cmd --check` | `zsh Launch.command --check` |
| 换端口 - Alternate port | `.\Launch.cmd --port 3081` | `zsh Launch.command --port 3081` |

### 验证与退出 - Verify and stop

1. 首次启动可能提示用 npx 下载 Node 和官方 Harness. 确认后等待桌宠窗口启动. The launcher prefers installed dsh and otherwise uses npx with Node 24.22.3 and Harness 0.3.0-rc.4.
2. 等待终端显示本机网页地址和 `Desktop pet ready`, 桌面右下角会出现挥手的浣熊. Wait for both the local web address and the pet ready message.
3. 在新打开的 Harness 页面登录或配置模型. 可以请助手读取本项目的 README 来试试动作. Configure the model in the new page, then ask it to read this README. Model access and charges depend on your provider.
4. 保持终端开启. 右击选择退出只关闭桌宠. 按 Control+C 结束这次启动的服务和桌宠. Keep Terminal open. Quit pet closes only the companion. Control+C stops the session.

## 安装助手 SOP - Agent installation procedure

1. 确认用户选择 DeepSeek Harness, 自动识别当前操作系统. 找到 `source/harness` 或完整解压目录. Detect the OS, locate the launcher and leave ChatGPT Pets and other profiles unchanged.
2. 先按上表执行自检. Windows 使用原生 PowerShell, 检查 `node -v` 和 .NET Framework. macOS 检查 `xcrun --find swift`. Run the matching check command. Verify dsh or npx for full mode. If the user requests only a preview, run the preview command and stop there.
3. 在可保留的终端启动上表对应命令. 端口占用时选其他端口. Start in a persistent terminal. Never stop unrelated processes or share local access tokens.
4. 确认本机网页和桌宠就绪提示, 分别报告是否测试过真实对话. Verify the local service and desktop ready message. Preview alone does not confirm integration. Let the user handle sign-in.

## 排错 - Troubleshooting

- **窗口没出现 / No pet** - 在终端运行自检以查看错误. Run the check command above to verify all 57 frames and the review flash.
- **Windows 无法启动 / Windows startup** - 确认使用 64 位 Windows 和 .NET Framework 4.8, 在解压目录里运行 `.\Launch.cmd --check`. If organizational policy blocks local compilation, contact your administrator.
- **桌宠不跟随任务 / No response** - 只跟随本次启动的 Harness 服务, 请使用新打开的页面. Tasks in other desktop or browser sessions do not drive this pet.

启动器只临时加载插件. 插件只把动作编号传给桌宠窗口. The launcher uses a temporary patch and sends only animation numbers to the companion. [Harness 官方项目 - Upstream](https://github.com/deepseek-ai/deepseek-harness)
