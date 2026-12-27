import subprocess, numpy as np
from faster_whisper import WhisperModel
from importlib.metadata import version
print(version('faster-whisper'))
audio = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','demo.mp3','-ac','1','-ar','16000','-f','f32le','-']), np.float32)
model = WhisperModel('base', device='cpu', compute_type='int8')
for hint in [None, 'GitHub、Docker、Redis、Python、README。', 'GitHub、Docker、Python、README。']:
    segments, _ = model.transcribe(audio, language='zh', beam_size=5, temperature=0, initial_prompt=hint)
    for s in segments:
        print(f'{s.start:.2f}-{s.end:.2f} {s.text}')
    print()
