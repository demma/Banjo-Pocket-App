"""Gera index.html (PWA) a partir de app.html. Uso: python3 build.py"""
from pathlib import Path
root = Path(__file__).parent
app = (root / "app.html").read_text(encoding="utf-8")
head = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1e1815">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icons/icon-180.png?v=3">
</head>
<body>
"""
tail = """
<script>
// iPhone, app na Tela de Início: a janela pode vir mais curta que a tela (falta a altura da barra
// de status) e o que passa dela não é desenhado. O app fica dentro da janela; como a faixa que
// sobra embaixo já separa os botões da barra do sistema, a margem inferior é dispensada.
(function () {
  var root = document.documentElement, probe = document.createElement('i');
  probe.style.cssText = 'position:fixed;visibility:hidden;width:0;height:0;padding-top:env(safe-area-inset-top,0px)';
  document.body.appendChild(probe);
  function fit() {
    var portrait = matchMedia('(orientation: portrait)').matches;
    var sh = portrait ? Math.max(screen.width, screen.height) : Math.min(screen.width, screen.height);
    var short = !!navigator.standalone && sh > window.innerHeight + 1 && parseFloat(getComputedStyle(probe).paddingTop) > 0;
    root.classList.toggle('curta', short);
  }
  fit();
  window.addEventListener('resize', fit);
  window.addEventListener('orientationchange', function () { setTimeout(fit, 300); });
})();
if ('serviceWorker' in navigator) {
  window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
}
</script>
</body>
</html>
"""
import re
ver = re.search(r"var APP_VERSION='([^']+)'", app).group(1)
(root / "index.html").write_text(head + app + tail, encoding="utf-8")
sw = (root / "sw.js").read_text(encoding="utf-8")
sw = re.sub(r"const CACHE = 'banjo-de-bolso-[^']*';", "const CACHE = 'banjo-de-bolso-" + ver + "';", sw)
(root / "sw.js").write_text(sw, encoding="utf-8")
print("index.html gerado · versão", ver)
