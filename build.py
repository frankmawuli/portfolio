import re
s = open('d:/markdownn/portfolio.html', encoding='utf8').read()
icons = re.search(r'  var ICONS = \{.*?\n  \};', s, re.S).group(0)
t = open('d:/portfolio/tpl.html', encoding='utf8').read()
open('d:/portfolio/index.html', 'w', encoding='utf8').write(t.replace('/*ICONS*/', icons))
print('ok', len(icons))
