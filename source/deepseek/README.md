# 蓝色浣熊 - Blue Raccoon for DeepSeek

非官方 Chrome 扩展, 仅适用于电脑端 https://chat.deepseek.com/ . 与 ChatGPT 版独立运行, 无需 API Key.

## 安装 - Install

1. 解压 `lanshao-deepseek.zip` 到长期保留的文件夹. Extract the ZIP to a permanent folder.
2. 用 Chrome 打开 `chrome://extensions`, 打开"开发者模式", 点击"加载已解压的扩展程序". Enable Developer mode and choose **Load unpacked**.
3. 选择包含 `manifest.json`, `pet.js` 和 `spritesheet.png` 的解压目录. Choose the extracted folder containing those three files. The source directory alone lacks the sprite sheet.
4. 刷新 DeepSeek 聊天页. 蓝色浣熊会在右侧挥手, 随后进入待机. Reload the DeepSeek chat tab. Blue Raccoon waves, then sleeps.

## 使用 - Controls

- 在输入框按 Enter 或点击能识别的发送按钮, 进入等待, 最长 15 秒. Enter or a recognized send button starts the loading animation.
- 检测到回复区域更新或可见的停止生成按钮时, 播放工作动画. 最后一个信号消失约 3 秒后恢复待机. Visible stop controls or changes in the reply area trigger work. Idle resumes about three seconds after the last signal.
- 点一下挥手, 左右拖动跑步, 右键播放写轮眼. Click to wave, drag to run, right-click for Sharingan.
- 点蓝色浣熊后按数字键 1-9 预览待机, 右跑, 左跑, 挥手, 写轮眼, 出错, 等待, 工作, 审阅. Click Blue Raccoon and press 1-9 to preview all nine states in sheet order.

页面信号只能估计对话进度. 加载历史消息也可能触发工作, 长时间无输出且没有可识别的停止按钮时可能提前待机. 出错与审阅仅供手动预览. 扩展不读取聊天正文, 不发出外部请求, 不保存对话. 若需停用, 在扩展管理页关闭后刷新聊天页.

This unofficial overlay estimates activity from the page. History updates can trigger work. Long pauses without a recognized stop button may look idle. Error and review are manual only. The extension does not read message text, transmit data or save conversations. Disable it on the extensions page and reload the chat to remove it.
