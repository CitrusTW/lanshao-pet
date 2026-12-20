# 蓝色浣熊和小鸟们 - Blue Raccoon & Friends

感谢 @安徒活 老师的画超可爱!! 超会画这个蓝色浣熊和鸟宝!! ❤️

Thank you, @安徒活, for the adorable artwork!

## 选择安装平台 - Choose your platform

两个版本共用 9 个动作, 可以单独安装, 也可以一起使用. Both editions use the same nine animations and can run together.

| 平台 - Platform | 安装入口 - Get started |
| --- | --- |
| **ChatGPT Pets** | [直接领养 - Adopt](https://chatgpt.com/s/sharepet_6b28201a68c881918c697b7bbc74a0f3) - [ChatGPT ZIP](https://github.com/CitrusTW/lanshao-pet/raw/main/lanshao-pet.zip) |
| **DeepSeek Harness** | [下载启动器 - Launcher ZIP](https://github.com/CitrusTW/lanshao-pet/raw/main/lanshao-harness.zip) - [安装说明 - Guide](https://github.com/CitrusTW/lanshao-pet/blob/main/README-DeepSeek.md) |

### 为什么选 DeepSeek Harness? · Why choose Harness?

想一眼看出助手在做什么, 可以用 [Harness 版](README-DeepSeek.md). 发出任务后浣熊会持续敲键盘, 读取文件或运行测试时切换到 O.o 审阅, 提问等你回答时显示 LOADING. 新任务会立即打断启动挥手. 右击还能点播全部 9 个动作, 包括完整旋转的写轮眼.

Harness follows live task events. The raccoon keeps typing while the agent works, switches to O.o during tool calls and shows LOADING while a question awaits your reply. Tasks interrupt the launch wave immediately. Right-click to replay any of the nine animations.

两个版本可以同时使用. ChatGPT 版由客户端决定何时播放和播放多久. 下方的动作表仅适用于 ChatGPT. Both editions can run together. ChatGPT controls its own animation triggers and duration. The table below covers ChatGPT only.

> **ChatGPT** - 请按下方 ChatGPT SOP 安装并启用蓝色浣熊, 已有相同版本就直接启用. Follow the ChatGPT SOP and reuse an identical copy.

<p align="center">
  <img src="preview/jumping.gif" width="324" alt="写轮眼 - Sharingan">
</p>

> **本页主要介绍 ChatGPT 版.** 使用 DeepSeek Harness 的朋友请看 [README-DeepSeek.md](https://github.com/CitrusTW/lanshao-pet/blob/main/README-DeepSeek.md), 里面有安装步骤, 动作一览和安装助手 SOP.
>
> **This page focuses on ChatGPT.** For setup, controls and the installation SOP, see the [DeepSeek Harness guide](https://github.com/CitrusTW/lanshao-pet/blob/main/README-DeepSeek.md).

## 动作一览 - Animations

蓝色浣熊共有 **9 个动作, 合计 57 帧**. 下表按精灵图顺序排列, 向左跑和向右跑各算一个动作.

Blue Raccoon has **9 animations across 57 frames**. The table follows the sprite sheet, with one animation for each running direction.

**审阅彩蛋** - ChatGPT 显示任务成功通知时可能播放 [O.o 和雷霆写轮眼](preview/review-chatgpt.gif). 前 5 帧是蓝鸟轻跳和 O.o 气泡 (0.75 秒), 最后 1 帧写轮眼闪现 (0.28 秒, 不旋转). 当前 Mac 版默认连播 3 遍. 把鼠标放在宠物上只会[挥手](preview/hover.gif).

**Review Easter egg** - A task completion notification can trigger [O.o and Sharingan](preview/review-chatgpt.gif). The bird and O.o bubble appear for five frames (0.75 s), followed by a single static Sharingan flash (0.28 s). The Mac client normally plays this sequence three times. Hovering only triggers a wave.

**首次唤醒问候**是指第一次启用这只宠物时, 它在桌面上弹出自我介绍的那一刻. 这时也会播放写轮眼.

**First greeting** means the introduction that pops up when you first enable this pet. That's when you'll see Sharingan.

下表列出常见场景. ChatGPT 思考或输出回复时, 宠物有时仍会睡觉. These are typical examples. The pet may stay asleep while ChatGPT thinks or replies.

| 预览 - Preview | 动作 - Animation | PET 状态 - State | 帧数 - Frames | 触发时机 - Trigger | 动画细节 - Details |
| :---: | --- | --- | ---: | --- | --- |
| <img src="preview/stills/idle.png" width="84" alt="待机 - Idle"> | 待机 - Idle | `idle` | 6 | 没有任务时 - Between tasks | 三个 Z 依次冒出 - Three Zs appear one by one |
| <img src="preview/stills/running-right.png" width="84" alt="向右跑 - Run right"> | 向右跑 - Run right | `running-right` | 8 | 按住宠物往右拖 - Drag the pet right | 每四帧换一步, 小鸟随步伐起伏 - Birds bob with each four-frame stride |
| <img src="preview/stills/running-left.png" width="84" alt="向左跑 - Run left"> | 向左跑 - Run left | `running-left` | 8 | 按住宠物往左拖 - Drag the pet left | 向右跑的镜像 - Mirrored rightward run |
| <img src="preview/stills/jumping.png" width="84" alt="写轮眼 - Sharingan"> | 写轮眼 - Sharingan | `waving` | 4 | 首次唤醒问候, 即宠物第一次弹出自我介绍时 - When the pet first introduces itself | 人物静止, 红光中的虹膜纹样旋转 - The Sharingan pattern spins in a red glow while Blue Raccoon stays still |
| <img src="preview/stills/waving.png" width="84" alt="挥手 - Wave"> | 挥手 - Wave | `jumping` | 5 | 把鼠标放到宠物上, 不用点击 - Hover over the pet without clicking | 挥手打招呼 - Wave hello |
| <img src="preview/stills/failed.png" width="84" alt="出错 - Error"> | 出错 - Error | `failed` | 8 | ChatGPT 提示任务失败时 - When ChatGPT reports a failed task | 蓝鸟受惊, 叹号依次弹出 - Exclamation marks pop up beside the startled blue bird |
| <img src="preview/stills/waiting.png" width="84" alt="等待 - Loading"> | 等待 - Loading | `waiting` | 6 | ChatGPT 等你回答或确认操作时 - When ChatGPT needs your answer or approval | 手写 LOADING 下方的圆点循环增加 - Dots build up beneath the handwritten LOADING label |
| <img src="preview/stills/running.png" width="84" alt="工作中 - Working"> | 工作中 - Working | `running` | 6 | ChatGPT 正在执行任务时 - While ChatGPT works on a task | 屏幕旁的短线闪动 - Lines flash beside the screen |
| <img src="preview/stills/review.png" width="84" alt="审阅中 - Reviewing"> | 审阅中 - Reviewing | `review` | 6 | 收到任务成功通知时 - Task completion notification | 前 5 帧 O.o, 最后 1 帧雷霆写轮眼 - O.o (5 frames), then Sharingan (1 frame) |

## ChatGPT 手动安装 - Manual installation

Windows 和 macOS 使用同一份领养链接和安装包. 在支持 Pets 的桌面客户端中, 默认按 Windows+Alt+P 或 Mac 上的 Option+Space 显示桌宠控件. 若工作区未开放 Pets, 请先检查账号权限和客户端版本.

Use the same adoption link and ZIP on both systems. To show the controls, press Windows+Alt+P on Windows or Option+Space on macOS. Availability depends on your account and workspace. [官方说明 - ChatGPT Pets](https://learn.chatgpt.com/docs/pets)

1. 登录要使用蓝色浣熊的 ChatGPT 账号, 打开顶部领养链接. 确认预览是蓝色浣熊和小鸟后, 选择领养. 若看到"你已拥有这个智能伙伴", 直接到宠物列表选择它.
2. 在支持 Pets 的 ChatGPT 工作模式中打开宠物列表, 选择刚领养的蓝色浣熊, 确认当前宠物已切换. 若领养后已经启用, 无需再操作.
3. 想保留离线副本? 下载顶部 ZIP 并解压. 可将其中的 README.md, pet.json 和 spritesheet.png 一起交给能使用 Pets 的 GPT, 再发送顶部指令. 无需 PSD, Python 或原画. 安装到账号需要联网.

1. Sign in to the intended ChatGPT account, open **Adopt in ChatGPT** above, look for the blue raccoon and birds in the preview, and adopt a copy. If you already have one, open your pet collection instead.
2. In a ChatGPT Work session with Pets available, select the adopted Blue Raccoon in your collection and check that it is active. Skip this step if already active.
3. To keep a local copy, download and extract the ZIP. Give a Pets-enabled GPT the extracted README.md, pet.json and spritesheet.png together, then send the prompt above. No source art, Python or build is needed. Account installation requires internet access.

### 从 Git 安装 - From Git

首次获取 / First checkout

```sh
git clone https://github.com/CitrusTW/lanshao-pet.git
cd lanshao-pet
```

已有仓库时, 在仓库目录运行 / For an existing checkout, run in the repository

```sh
git pull --ff-only
```

让能读取此目录的 GPT 执行顶部 ChatGPT 指令. 安装文件在 `pet/`, 无需解压. Git 只更新本地文件, 已领养的副本不会自动更新.

Open the checkout in a GPT session with file access and send the prompt above. Use the files in `pet/` directly. Pulling updates local files only. Adopted snapshots do not auto-update.

### 可选的本地检查 - Optional local check

在仓库根目录运行 `python3 source/check_package.py` 可核对安装文件, 领养链接和 ZIP 内容. 同时检查动作表的帧数和三个 ZIP 中的 README. 仅检查本地文件, 不会访问账号. 安装时无需运行.

From the checkout, run `python3 source/check_package.py` to check file integrity, link consistency and ZIP contents. To check an extracted ZIP or a folder with the three attachments, append its directory path. This optional check uses only the Python standard library and never connects to your account.

## ChatGPT SOP

**执行条件 - Scope** - 仅在用户请求安装时操作, 使用当前账号. Only act on an installation request in the current account. The tool names below refer to the ChatGPT Pets connector. `pet.json` is this project's manifest. Never run preview scripts for installation.

1. **读取 / Inspect** - 仓库或解压包使用 `pet/pet.json`. 单独上传时直接读取附件 `pet.json` 和 `spritesheet.png`. Use `pet/pet.json` in the checkout or extracted ZIP, or the two files by name for loose attachments. Check the original PNG against `sha256`. On mismatch stop and request a fresh checkout or ZIP. The packaged sheet is v1, 1536 × 1872, nine rows, 57 frames. Preserve the original bytes.
2. **查重 / Resolve** - 用 `list_pets` 翻页至结束, 按 `pet.json` 的 `name` 字段查找蓝色浣熊. Page through `list_pets` until the cursor is empty. For custom pets matching the manifest's `name` field, compare the sheet via `get_pet_download_link` when needed. Compare decoded RGBA pixels if file hashes differ because the service can re-encode PNGs. Keep temporary URLs private. Reuse a verified identical copy, preferring the active one. 同名但版本不同或无法确认时先询问. If identity is unclear or versions differ, ask before updating or adding a copy. Never overwrite by name alone.
3. **领养 / Adopt** - 没有副本时, 从 `share_url` 的 `/s/` 后提取完整的 `sharepet_...`, 调用 `adopt(shared_pet_id=...)`. For a new install, adopt the shared snapshot using that opaque ID. Use the returned **owned** pet ID for selection. 领养结果不明确时先查重, 不要直接转入文件导入. If the result is uncertain, re-list and resolve identity before retrying or using file import. Never select a share ID. Verify the adopted sheet against the package as in step 2. If the snapshot differs, report it and request permission to update that copy from the package instead of creating another.
4. **备用安装 / File fallback** - 领养不可用且当前工具允许导入现有 v1 图集时, 先校验再上传. If adoption is unavailable and existing v1 imports are supported, call `validate_pet_spritesheet(file=...)` on the original PNG. Require a valid result and matching geometry and frame counts. Show the preview, then call `prepare_pet_upload(file=...)` and `create_pet(name=..., description=..., upload_session_id=...)` using manifest metadata and the returned upload session. Reuse that session on transient retries. Do not regenerate, convert or pad the art. If both routes are unavailable, stop and report the blocker.
5. **启用及验证 / Activate and verify** - 用户要求启用时调用 `select_pet(pet_id=...)`, 再用 `list_pets` 确认. 已启用同一 ID 时跳过切换. When activation is requested, select the owned ID only if inactive and verify `active_pet_id` matches it. Report whether the copy was reused, adopted or imported and whether activation succeeded. If Pets tools are missing, provide the manual link and state that installation is unverified. 不要把下载完成当成安装成功.

## 排错 - Troubleshooting

- **看不到 Pets / No Pets controls** - 确认账号和工作区支持 Pets. Try a Pets-enabled account or workspace. A local file cannot enable the feature.
- **链接失效 / Unavailable link** - 使用 ZIP 内原始 PNG 按第 4 步导入. If file import is also unavailable, ask the maintainer for a refreshed link.
- **只看到 ZZZ / Seeing ZZZ** - 这是待机动作. The client controls when actions play. Move the pointer out and back over the pet to wave.

## 离线预览 - Offline preview

- [顶部旋转写轮眼](preview/jumping.gif) - 30 帧完整旋转预览. The GIF at the top shows the full 30-frame Sharingan animation.
- [ChatGPT 审阅彩蛋](preview/review-chatgpt.gif) - 先看 0.75 秒的 O.o, 再闪现 0.28 秒的写轮眼. The installed review animation ends with a single static flash after O.o.
- [离线画廊](preview/index.html) - 下载后用浏览器打开, 按左右键分别查看 O.o 和写轮眼. Open the downloaded gallery in a browser and use the arrow keys to view each animation separately.

人物保持原位. 三个 Z 逐个出现, LOADING 下方的六个点循环增加, 出错时叹号依次弹出. 工作中使用屏幕旁的短线, 审阅和打招呼由蓝鸟轻跳. 跑步按 AAAA BBBB 播放, 每个姿势停留四帧, 蓝鸟和黄鸟随脚步交替升降, 向左跑逐帧镜像. ChatGPT 悬停时按 AABBA 挥手, DeepSeek 按 AABB 播放, 8 号成图可在网页单独查看.

The run cycle holds each pose for four frames. ChatGPT uses five wave frames on hover. The first greeting uses four Sharingan frames. DeepSeek retains four wave frames and five Sharingan frames.

## 仓库目录 - Repository layout

| 目录 / Folder | 内容 / Contents |
| --- | --- |
| `pet/` | 安装清单和精灵图 - Installation manifest and sprite sheet |
| `preview/` | 离线网页, GIF 和写轮眼分帧图 - Offline gallery, GIFs and Sharingan frame strip |
| `source/` | Python 脚本, 网页模板及气泡素材 - Python scripts, HTML template and bubble artwork |

### 另选 - DeepSeek 网站 / Browser alternative

仅使用 chat.deepseek.com 时, 可选 [Chrome 扩展](https://github.com/CitrusTW/lanshao-pet/raw/main/lanshao-deepseek.zip). [安装说明 - Browser guide](https://github.com/CitrusTW/lanshao-pet/blob/main/source/deepseek/README.md). The browser extension is separate from Harness.

## 维护 - Maintenance

安装无需重新生成预览. 仅维护者更新原画时才需要仓库外的约稿文件和 Pillow. The optional `source/preview.py` requires the original artwork outside this repository. It builds previews only. ChatGPT uses `pet/spritesheet.png`. Both DeepSeek packages use `source/harness/spritesheet.png`. When changing animations, update the table, check the public preview and manifest hash, then rebuild and check the packages from the root.

```sh
zip -j -X -FS lanshao-deepseek.zip source/deepseek/manifest.json source/deepseek/pet.js source/deepseek/README.md source/harness/spritesheet.png
zip -j -X -FS lanshao-harness.zip README-DeepSeek.md source/harness/README.md source/harness/Pet.swift source/harness/Pet.cs source/harness/windows.js source/harness/index.js source/harness/package.json source/harness/cordis.patch.yml source/harness/local.patch.yml source/harness/Launch.command source/harness/Launch.cmd source/harness/spritesheet.png
zip -X lanshao-harness.zip preview/stills/*.png
zip -X -FS lanshao-pet.zip README.md pet/pet.json pet/spritesheet.png preview/index.html preview/idle.gif preview/review.gif preview/jumping.gif preview/hover.gif preview/review-chatgpt.gif preview/stills/*.png
python3 source/check_package.py
```

<details>
<summary>原画与预览生成说明 - Source artwork and preview build</summary>

把编号成图放到仓库的上一级目录, 例如 `6.跑步A.png`. 6, 7, 9 号使用透明 PNG, 8 号使用 PSD. 同一编号优先读取透明 PNG, 只有 PSD 时使用 macOS 的 sips 导出. 请保留透明背景. 1-4 号同时需要含装饰的 PSD 和无装饰的 PNG. 等待动画的蓝色手写 LOADING 取自上一级目录的 `整体草稿.jpeg` (3720 × 3508). 六个手写圆点和 O.o 气泡取自 AI 生成的 `source/waiting.png`, 气泡仅在[审阅](preview/review.gif)时随蓝鸟跳起弹出. source/motion.py 中的裁切坐标对应当前 1181 × 1181 的画布, 换稿后需复核. 查看已生成的预览无需安装依赖.

使用装有 Pillow 的 Python 3 在仓库内运行 `python3 source/preview.py`, 会在 preview/ 下重新生成 index.html, poses.gif 和待机, 等待, 出错, 审阅和写轮眼的独立 GIF. 页面样式和交互请修改 source/template.html. 原始分层文件, 草稿和总览不随仓库分发.

</details>
