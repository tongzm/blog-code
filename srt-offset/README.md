# AI 字幕慢了两秒，怎样判断能不能整轨平移

在此目录用 Python 3.14 的独立环境运行 `python -m pip install -r requirements.txt`，再运行 `python check.py`，对照 result.txt（毫秒）。仅用手写三句 SRT 和两组模拟开口时刻，不做语音识别。固定组生成 fixed.srt，漂移组只计算；再次运行前移走生成文件。不能替代全片听校。
