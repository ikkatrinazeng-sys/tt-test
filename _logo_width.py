import glob, re

for f in glob.glob('*.html'):
    txt = open(f, encoding='utf-8').read()
    # 先清除已有的 width 属性，再统一追加 width="160"
    new = re.sub(
        r'(<img\b[^>]*src="taptap_logo\.svg"[^>]*?)(\s+width="[^"]*")?(\s*/>)',
        r'\1 width="160"\3',
        txt
    )
    if new != txt:
        open(f, 'w', encoding='utf-8').write(new)
        print(f, 'updated')
    else:
        print(f, 'no match')
