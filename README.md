# It Has Begun · Acoustic

STARSET《It Has Begun》的非官方原声重编练习。以《Vessels 2.0》的五首 Acoustic 版本为参考，保留原唱和草稿里的下行弦乐动机，用钢琴、钢弦与尼龙弦吉他、弦乐、木贝斯和轻打击乐重新配器。

**D 小调 · 64 BPM · 4/4 · 4 分 03.75 秒 · 44.1 kHz**

## 先选一个入口

| 想做的事 | 打开的位置 |
| --- | --- |
| 查看公开的混音布局 | [projects](projects/) 中的 01 或 03。模板只有编排、分轨引用与混音台设置，打开时会提示缺少音频 |
| 试听本地最新版 | `local/outputs/Vocal Recovery/03 - Acoustic - Vocals V2.wav`
| 继续混音 | 本地 Sessions 目录中的 03，使用重新分离的人声。01 保留初版人声 |
| 修改音符 | 同目录的 02 Score，包含 118 个 Pattern、3,124 个音符，旁边有 MIDI 和《工程说明与和弦》 |
| 对比人声 | 本地 Vocal Recovery 目录的 04，每组先旧后新。01 是清理版，02 是伴奏抵消结果 |

本地 Sessions 的完整路径为 **local/outputs/It Has Begun - Sessions/**。移动时请带上同目录的 WAV。混音台 1–3 分别控制主唱、长音和人声空间效果。主歌在 0:15 进入，2:30 由钢琴回应主唱，3:45 回到开头动机。

## 仓库与本地档案

Git 只收录文档、[处理脚本](src/) 和两份不含音频的混音模板。完整档案中的 local 目录由本地持有人保管，克隆仓库不会获得录音或完整曲谱。

- **local/sources** 保存原工程、原曲 MP3、Vocalonly.wav 和 E、O 两条伴奏。
- **local/references** 保存五首 Acoustic 参考曲。**local/extras** 单独存放后来发现的成品和字幕，未参与本次分离。
- **local/score.py** 保存本曲具体音符与演奏规则。**local/SHA256SUMS** 记录归档文件校验值。
- **local/build** 用于重新生成文件，可与归档的 local/outputs 分开比较。

## 人声恢复

在仓库根目录使用 Python 3.12。自行准备有权使用的素材，放入 local/sources。原曲文件命名为 Original.mp3 或保留 Starset 开头的原文件名，另需 Vocalonly.wav、06 - [E] It Has Begun.mp3 和 06 - [O] It Has Begun.mp3。

~~~powershell
python -m pip install -r requirements.txt
python src/sep.py
python src/recover.py
~~~

sep.py 检查时间差。原始素材中 E 伴奏在 44.1 kHz 下需要后移约 59,766 个采样点。O 的编配差异较大，仅用于比较。recover.py 逐频段估算抵消量，以旧人声辅助保留叠唱。结果位于 local/build，diff.wav 为抵消结果，rec.wav 为清理版。强唱和长音仍可能有乐器残留。换用其他发行版时需重新核对偏移、增益和裁切点。

## 本地完整工程重建

以下步骤还需要本地曲谱、原始 untitled.flp 和前述人声恢复结果。使用 FL Studio 20.8.4、DirectWave、FPC、原厂 Packs 和 Ample Guitar M VST3。可用环境变量 FL_HOME 指向安装目录。脚本依赖这份草稿的通道顺序与 FLP 事件布局，其他版本请先备份并核对。

1. 运行 **python src/produce.py**，用 FL Studio 将 local/build/bounce 中的 0–8 号工程分别导出为同名 44.1 kHz 立体声浮点 WAV，保留起始静音。
2. 依次运行 **python src/mix.py i a**、**python src/voice.py** 和 **python src/session.py print**，生成分轨、混音工程、谱面工程和 MIDI。
3. 依次运行 **python src/master.py**、**python src/revise.py** 和 **python src/ab.py**，导出初版、V2 与人声对比。结果位于 local/build/outputs。插件采样与渲染设置可能造成细微差别。

## 发布范围

请阅读[人机协作声明](COLLABORATION.md)和[工程开源与原曲版权声明](COPYRIGHT.md)。发布前用 git diff --cached --stat 核对文件，保留 local 的忽略规则。
