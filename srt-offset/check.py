import pysubs2

subs = pysubs2.load('sample.srt', encoding='utf-8-sig')
if len(subs) != 3:
    raise ValueError('需要三条示例字幕')
for name, speech in [('固定', [1000, 11000, 21000]),
                     ('漂移', [1000, 10500, 20000])]:
    subs = pysubs2.load('sample.srt', encoding='utf-8-sig')
    delta = [s.start - a for s, a in zip(subs, speech)]
    residual = [x - delta[0] for x in delta]
    print(name, '原差', delta, '试移后', residual)
    if any(residual):
        print('跳过：偏差不一致')
        continue
    if min(s.start for s in subs) < delta[0]:
        raise ValueError('平移会越过零点')
    subs.shift(ms=-delta[0])
    with open('fixed.srt', 'x', encoding='utf-8') as f:
        f.write(subs.to_string('srt'))
    out = pysubs2.load('fixed.srt', encoding='utf-8')
    print('回读', [(s.start, s.end) for s in out])
