from faster_whisper import WhisperModel

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

segments, info = model.transcribe(
    "demo.mp3",
    language="zh",
    beam_size=5,
    temperature=0,
    initial_prompt="GitHub、Docker、Redis、Python、README。"
)

for segment in segments:
    print(
        f"[{segment.start:.2f} - "
        f"{segment.end:.2f}] {segment.text}"
    )
