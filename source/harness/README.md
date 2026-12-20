# 蓝色浣熊 - Launcher for DeepSeek Harness (Mac)

非官方 macOS 启动器. 它启动本机 Harness Web 服务和独立的透明悬浮桌宠. 已打开的 DeepSeek 桌面客户端, 官网聊天和 ChatGPT 会话不会被接管. 两个平台可以同时使用.

This unofficial launcher runs a local Harness Web session with a floating macOS companion. It only follows tasks in that Harness process. It can run alongside ChatGPT Pets.

## 快速启动 - Quick start

1. 需要 Mac, Apple 命令行开发工具和 Node.js (含 npm). 终端运行 `xcode-select --install` 可安装开发工具. 已有可运行的 `dsh` 时优先使用. 测试环境为 Apple 芯片 Mac 和 Harness 0.3.0-rc.4.
2. 解压到单独文件夹. 双击 `Launch.command`, 或在解压目录执行 `zsh Launch.command`. 从 Git 仓库根目录则执行 `zsh source/harness/Launch.command`. 首次可能提示用 npx 下载 Node 和官方 Harness, 按提示确认并等待 Swift 编译.
3. 在自动打开的本机 Harness 页面中设置模型或登录, 再发送任务. 模型权限及费用取决于你使用的服务. 若默认端口已占用, 运行 `zsh Launch.command --port 3081`.
4. 终端按 Control+C 停止本次服务和桌宠. 右击蓝色浣熊并选择退出仅关闭桌宠. 下次重新运行启动器即可. 只想预览可运行 `zsh Launch.command --preview`, 无需 Node 或模型账号.

On a Mac with Apple Command Line Tools and Node.js/npm, extract the ZIP into its own folder. Run `zsh Launch.command` there or `zsh source/harness/Launch.command` from a checkout. The launcher prefers an installed dsh and otherwise prompts to fetch the pinned CLI with npx. Configure your model in the local Harness page. Keep Terminal open. Control+C stops the session. Use `--preview` for the pet alone or `--port 3081` to choose another port.

## 动作 - Controls

- 空闲待机, 任务运行 (包括思考与输出)显示工作, 工具调用显示审阅, ask_user_question 等提问工具显示等待, 报错短暂显示出错. 并行任务优先显示等待, 审阅, 工作.
- 点一下挥手, 拖动向左或向右跑, 右击菜单选择写轮眼或预览任一动作.
- Idle, working, tool activity, user questions and errors follow Harness events. Click to wave, drag to run, right-click to preview Sharingan or any of the nine animations.

## 给安装助手 - Agent instructions

仅在用户选择 Harness 时使用此流程. 保留 ChatGPT 宠物和配置. 检查 macOS, Swift 和 dsh 或 npx, 运行上面的启动器. 确认网页启动和终端出现 `Desktop pet ready`. 不要把预览当成已连接的会话.

For Harness, preserve ChatGPT settings. Check macOS, Swift and dsh or npx, then run the launcher. Verify both the local service and the desktop ready message. Preview alone does not verify integration. Never request credentials in chat.

启动器使用临时 --patch, 不向用户配置写入永久插件. 插件仅向 Swift 子进程发送动作编号. 官方 Harness 照常使用其自身配置和存储.
The temporary patch adds no persistent plugin entry. Only numeric animation states pass to Swift. Harness uses its normal profile and storage.
