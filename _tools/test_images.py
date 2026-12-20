from images import optimize, Image, Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as temp:
    root = Path(temp)
    d = root/'images'
    d.mkdir()
    Image.effect_noise((2000,800),40).save(d/'test.jpg')
    Image.new('RGBA',(2048,100),(255,0,0,100)).save(d/'test.png')
    f = root/'index.html'
    f.write_text('<img src="/ai-zahuopu/images/test.jpg?v=1"><img src="images/test.png"><img src="https://example.org/images/test.jpg">')
    optimize(root)
    assert Image.open(d/'test.webp').width <= 1600
    assert (d/'test.webp').stat().st_size < 200000
    assert Image.open(d/'test.png.webp').mode == 'RGBA'
    assert not (d/'test.jpg').exists()
    assert f.read_text() == '<img src="/ai-zahuopu/images/test.webp?v=1"><img src="images/test.png.webp"><img src="https://example.org/images/test.jpg">'
