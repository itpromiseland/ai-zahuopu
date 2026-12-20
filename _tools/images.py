"""Optimize a disposable Pages build, never the source checkout."""
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit
from html import unescape
from io import BytesIO
import re, sys
from PIL import Image, ImageOps

def optimize(root):
    mapping = {}
    for p in sorted((root/'images').rglob('*')):
        if not p.is_file() or p.suffix.lower() not in ('.jpg','.jpeg','.png'):
            continue
        dest = p.with_suffix('.webp')
        if dest.exists():
            dest = p.with_name(p.name+'.webp')
        if dest.exists():
            continue
        try:
            with Image.open(p) as src:
                if getattr(src, 'is_animated', False):
                    continue
                im = ImageOps.exif_transpose(src)
                im = im.convert('RGBA' if 'A' in im.getbands() or 'transparency' in im.info else 'RGB')
                wide = im.width > 1600
                if wide:
                    im = im.resize((1600,max(1,round(im.height*1600/im.width))),Image.Resampling.LANCZOS)
                for q in (85,78,70,62):
                    buf = BytesIO()
                    im.save(buf,'WEBP',quality=q,method=5)
                    if buf.tell() <= 200000:
                        break
                while buf.tell() > 200000 and im.width > 1000:
                    width = max(1000, int(im.width*0.85))
                    im = im.resize((width,max(1,round(im.height*width/im.width))),Image.Resampling.LANCZOS)
                    buf = BytesIO()
                    im.save(buf,'WEBP',quality=66,method=5)
                size = p.stat().st_size
                if not wide and buf.tell() >= size:
                    continue
                dest.write_bytes(buf.getvalue())
        except (OSError, ValueError, Image.DecompressionBombError) as err:
            print('Skipped',p,err)
            continue
        mapping[p.relative_to(root).as_posix()] = dest.name
        print(p,size,'->',dest,buf.tell())
    for f in root.rglob('*.html'):
        def replace(m):
            raw = m[2]
            path = urlsplit(unescape(raw))
            if path.scheme or path.netloc:
                return m[0]
            absolute = urljoin('/ai-zahuopu/'+f.relative_to(root).as_posix(),unquote(path.path))
            name = mapping.get(absolute.removeprefix('/ai-zahuopu/'))
            if not name:
                return m[0]
            url = re.split(r'[?#]',raw,1)[0]
            return m[1]+url[:url.rfind('/')+1]+quote(name)+raw[len(url):]+m[3]
        original = f.read_text(encoding='utf8')
        new = re.sub(r"""(\s(?:src|href)=["'])([^"']+)(["'])""",replace,original,flags=re.I)
        if new != original:
            f.write_text(new,encoding='utf8')
    for key in mapping:
        (root/key).unlink()
    return mapping

if __name__ == '__main__':
    optimize(Path(sys.argv[1]))
