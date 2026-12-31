# AI 字幕漏了一个前字，怎样用 Python 找出漏字和错字

示例为人工构造的四条字幕，不运行语音模型。Linux ARM64、Python 3.14.9 新虚拟环境测试。进入 subtitle-cer 目录，在激活的虚拟环境运行：

```bash
python -m pip install -r requirements.txt
python check.py
```

结果见 output.txt。cases.txt 用 UTF-8，第一行是人工核对的参考句，之后每行与同一个参考句比较，不要加空白分隔行。输出为候选编号、字符错误率、编辑类型、从零开始的参考位置、原片段和候选片段。位置按 JiWER 处理后的字符序列计算；插入发生在该位置之前。分值不代表语义影响，不读 SRT 或音频。只用脱敏文本。

[JiWER 4.0.0](https://github.com/jitsi/jiwer/tree/v4.0.0)
