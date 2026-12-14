base = open('d:/portfolio/index.html', encoding='utf8').read()
script = base[base.index('<script>'):]
extra = """<script>
(function () {
  var mq = document.getElementById('mq');
  var names = stack.map(function (s) { return s[0]; });
  var html = names.map(function (n) { return '<span>' + n + '</span>'; }).join('');
  mq.innerHTML = html + html;
  var rail = document.getElementById('rail'), prev = document.getElementById('prev'), next = document.getElementById('next');
  function step() { var c = rail.querySelector('.card'); return c ? c.getBoundingClientRect().width + 20 : 600; }
  function sync() {
    prev.disabled = rail.scrollLeft < 8;
    next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 8;
  }
  prev.addEventListener('click', function () { rail.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
  next.addEventListener('click', function () { rail.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
  rail.addEventListener('scroll', sync, { passive: true });
  rail.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { e.preventDefault(); next.click(); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); prev.click(); }
  });
  window.addEventListener('resize', sync);
  sync();
})();
</script>
"""
top = open('d:/portfolio/tpl3_top.html', encoding='utf8').read()
out = top + script.replace('</body>', extra + '</body>')
open('d:/portfolio/alt2.html', 'w', encoding='utf8').write(out)
print('ok')
