# 派神.AI · 博客配套代码

## [AI 自动字幕总写错专业名词？试试提前给它一份词表](./faster-whisper/)

用同一段录音测试三次：不给提示、提供五个词、只去掉 Redis。比较字幕，看哪些词改对了，哪些反而写错了。

### 准备录音

进入 `faster-whisper` 目录，把自己的录音命名为 `demo.mp3` 放在该目录。仓库不含音频或模型。可照着下面这段话录音：

> 今天我们聊聊 GitHub 上的开源项目。用 Docker 部署 Redis，再用 Python 写一个接口。最后，把使用说明写进 README。

### 运行

在解压后的仓库根目录打开终端，使用 Python 3（实测 Python 3.14、CPU、int8）。

```bash
cd faster-whisper
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python transcribe.py
```

Windows PowerShell 把激活命令换成 `.\.venv\Scripts\Activate.ps1`。首次运行需联网下载 base 模型。`transcribe.py` 与文中示例一致，直接读取 MP3，打印带时间戳的字幕。

### 复做三组对照

另外安装 FFmpeg，确认终端能运行 `ffmpeg -version`，然后在同一目录和虚拟环境中执行：

```bash
python compare.py
```

`compare.py` 用 FFmpeg 解码为 16 kHz 单声道浮点数据，依次输出无提示、五词提示、去掉 Redis 提示的结果，空行分隔。可在脚本的 `hint` 列表里替换词表。

[原始输出](./faster-whisper/results.txt) 来自文章中 11.064 秒的合成语音。第二组五个英文词都对了，但“部署”仍被写成“不屬”；第三组 Redis 变成 READES。换录音后结果可能不同，不能据此推算整体准确率。

上游项目：[SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper)。
