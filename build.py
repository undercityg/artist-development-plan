"""Regenerate the offline, self-contained index from editable source files."""
from pathlib import Path
root = Path(__file__).resolve().parent
page = (root / 'page.html').read_text(encoding='utf-8')
css = (root / 'style.css').read_text(encoding='utf-8')
css = '\n'.join(line for line in css.splitlines() if not line.startswith('@import'))
page = page.replace('<link rel="stylesheet" href="style.css">', '<style>' + css + '</style>')
page = page.replace('<script src="source.js" defer></script>', '')
page = page.replace('<script src="app.js" defer></script>', '')
scripts = (root / 'source.js').read_text(encoding='utf-8') + '\n' + (root / 'app.js').read_text(encoding='utf-8')
scripts = scripts.replace('</script', '<\\/script')
page = page.replace('</body>', '<script>' + scripts + '</script>\n</body>')
(root / 'index.html').write_text(page, encoding='utf-8')
print('Built standalone index.html')
