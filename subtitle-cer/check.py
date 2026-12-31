from pathlib import Path
import jiwer

path = Path(__file__).with_name('cases.txt')
lines = path.read_text(encoding='utf-8-sig').splitlines()
ref, *cases = lines
if not ref.strip() or not cases:
    raise ValueError('需要参考句和至少一条候选')
for i, text in enumerate(cases, 1):
    out = jiwer.process_characters(ref, text)
    print(f'{i} CER={out.cer:.2%}')
    for part in out.alignments[0]:
        if part.type == 'equal':
            continue
        a = part.ref_start_idx
        b = part.ref_end_idx
        c = part.hyp_start_idx
        d = part.hyp_end_idx
        old = ''.join(out.references[0][a:b])
        new = ''.join(out.hypotheses[0][c:d])
        print(part.type, a, repr(old), repr(new))
