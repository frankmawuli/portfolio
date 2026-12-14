import re
base = open('d:/portfolio/index.html', encoding='utf8').read()
script = base[base.index('<script>'):]  # shared script block incl. icons, to </html>
top = open('d:/portfolio/tpl2_top.html', encoding='utf8').read()
open('d:/portfolio/alt.html', 'w', encoding='utf8').write(top + script)
print('ok')
