# 蓝色浣熊和小鸟们 - DeepSeek Harness for Mac

[下载 Mac 启动器 - Download ZIP](https://github.com/CitrusTW/lanshao-pet/raw/main/lanshao-harness-mac.zip) - [ChatGPT 版](https://github.com/CitrusTW/lanshao-pet#readme) - [反馈问题 - Issues](https://github.com/CitrusTW/lanshao-pet/issues)

感谢 @安徒活 老师绘制的蓝色浣熊和小鸟! Artwork by @安徒活.

这是非官方 macOS 桌宠启动器. 它会启动本机 DeepSeek Harness Web 和一个透明悬浮窗口. 只有通过本次启动器打开的 Harness 任务会驱动桌宠. 可以和 ChatGPT Pets 同时使用.

This unofficial macOS launcher starts a local Harness Web session and a floating pet. It follows that Harness process only. It can run alongside ChatGPT Pets. For chat.deepseek.com, use the separate [Chrome extension](https://github.com/CitrusTW/lanshao-pet/blob/main/source/deepseek/README.md).

> **复制给安装助手 - Prompt**
>
> 请按 README-DeepSeek.md 的安装 SOP 启动蓝色浣熊. 保留 ChatGPT 配置, 检查 Harness 服务和桌宠是否都已启动.
>
> Follow the installation SOP in README-DeepSeek.md. Start Blue Raccoon, verify both Harness and the pet, and leave ChatGPT settings unchanged.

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

准备一台 Mac 和 Apple 命令行开发工具. 在终端运行 `xcrun --find swift`. 如果找不到 Swift, 运行 `xcode-select --install` 并完成安装. 完整模式还需要可用的 `dsh` 或 [Node.js 和 npm](https://nodejs.org/). 只看桌宠预览无需模型账号.

Use a Mac with Apple Command Line Tools. Check Swift with `xcrun --find swift`. Install the tools with `xcode-select --install` if needed. Full mode also requires a working dsh or Node.js with npm. Preview needs Swift alone.

### 方式 A - ZIP

下载顶部 ZIP, 解压到单独的文件夹. 双击 `Launch.command`, 或在包含该文件的目录打开终端运行下面的命令. 不要单独移走启动文件.

Extract the ZIP into its own folder. Double-click `Launch.command` or run this from the extracted directory. Keep the files together.

```sh
zsh Launch.command
```

### 方式 B - Git

首次下载 / First checkout

```sh
git clone https://github.com/CitrusTW/lanshao-pet.git
cd lanshao-pet
zsh source/harness/Launch.command
```

已有仓库时, 先按 Control+C 停止旧会话, 再在仓库根目录运行 / Stop the previous session with Control+C, then update from the repository root.

```sh
git pull --ff-only
zsh source/harness/Launch.command
```

### 验证与退出 - Verify and stop

1. 首次启动可能提示用 npx 下载 Node 和官方 Harness. 确认后等待 Swift 编译. The launcher prefers installed dsh and otherwise uses npx with Node 24.22.3 and Harness 0.3.0-rc.4.
2. 等待终端显示本机网页地址和 `Desktop pet ready`, 桌面右下角会出现挥手的浣熊. Wait for both the local web address and the pet ready message.
3. 在新打开的 Harness 页面登录或配置模型. 可以请助手读取本项目的 README 来试试动作. Configure the model in the new page, then ask it to read this README. Model access and charges depend on your provider.
4. 保持终端开启. 右击选择退出只关闭桌宠. 按 Control+C 结束这次启动的服务和桌宠. Keep Terminal open. Quit pet closes only the companion. Control+C stops the session.

## 安装助手 SOP - Agent installation procedure

1. 确认用户选择 Harness 和 macOS. 找到仓库的 `source/harness/` 或解压目录, 进入包含 `Launch.command` 的目录. Locate the launcher directory and confirm `Pet.swift`, `index.js` and `spritesheet.png` are together. Leave ChatGPT Pets and existing profiles unchanged.
2. 运行 `xcrun --find swift` 和 `command -v dsh || command -v npx`. Report missing prerequisites. For preview only, run `zsh Launch.command --preview` and stop there.
3. 完整模式运行 `zsh Launch.command`. 如果端口被占用, 使用 `zsh Launch.command --port 3081`. Start the launcher in a persistent terminal. Never stop unrelated services. Keep model credentials and tokenized local links private.
4. 分别确认网页服务和桌宠就绪. 仅看到预览不等于已连接 Harness. Verify both startup signals above. Report separately whether a real model task was tested. If sign-in is needed, let the user complete it in Harness.

## 排错 - Troubleshooting

- **只想看动画 / Preview only** - 在启动器目录运行 `zsh Launch.command --preview`, 右击选动作. Right-click to try each animation.
- **有网页但没宠物 / No pet** - 检查终端里的 Swift 报错, 在启动器目录运行 `swift Pet.swift spritesheet.png --check`. This checks the sprite sheet and review timing without opening a window.
- **宠物不跟随任务 / No response** - 确认使用本次启动的页面. 已打开的 DeepSeek App 和官网聊天不会驱动这个窗口. Only tasks in this launcher's Harness process drive the companion.

启动器只临时加载插件. 插件只把动作编号传给 Swift 窗口. The launcher uses a temporary patch and sends only animation numbers to the pet. [Harness 官方项目 - Upstream](https://github.com/deepseek-ai/deepseek-harness)
