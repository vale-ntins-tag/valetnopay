from pathlib import Path
import re,base64,json,hashlib
r=Path('dist');s=(r/'index.html').read_text();js=next(r.glob('index-*.js')).read_text();css=next(r.glob('index-*.css')).read_text();im=next(r.glob('muscle-bay-*.png'));js=js.replace(im.name,'data:image/png;base64,'+base64.b64encode(im.read_bytes()).decode())
s=re.sub(r'<script type="module"[^>]*src="[^"]+"[^>]*></script>',lambda m:'<script type="module">'+js.replace('</script','<\\/script')+'</script>',s)
s=re.sub(r'<link rel="stylesheet"[^>]*>',lambda m:'<style>'+css+'</style>',s)
def fingerprint(payload):
    return hashlib.sha256(payload).hexdigest()[:12]

def icon_url(name):
    # Served by Pages directly from the tracked public assets. Keep the URL
    # stable for the same bitmap and refresh it when the artwork changes.
    return f'./app/public/{name}?v={fingerprint((r / name).read_bytes())}'

s=s.replace('./apple-touch-icon.png',icon_url('apple-touch-icon.png'))
m=json.loads((r/'manifest.webmanifest').read_text())
for i in m['icons']:
    i['src']=icon_url(i['src'])
manifest=json.dumps(m,indent=2)+'\n'
s=s.replace('./manifest.webmanifest',f'./manifest.webmanifest?v={fingerprint(manifest.encode())}')
Path('publish').mkdir(exist_ok=True)
# Keep the local preview working with the same asset paths as GitHub Pages.
preview_icons=Path('publish/app/public')
preview_icons.mkdir(parents=True,exist_ok=True)
for name in ['apple-touch-icon.png','icon-192.png','icon-512.png']:
    (preview_icons/name).write_bytes((r/name).read_bytes())
Path('publish/index.html').write_text(s)
Path('publish/manifest.webmanifest').write_text(manifest)
# Stamp the service worker with a version derived from the published page, so
# every release gets its own cache and old caches are cleaned up on activate.
version=hashlib.sha256(s.encode()).hexdigest()[:12]
sw=Path('public/sw.js').read_text().replace('__VERSION__',version)
Path('publish/sw.js').write_text(sw)
print('publish/index.html, publish/manifest.webmanifest and publish/sw.js written, cache version',version)
