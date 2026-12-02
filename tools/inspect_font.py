import io
import struct
import zipfile
from collections import Counter


def read_font(data):
    stream = io.BytesIO(data)

    def integer():
        return struct.unpack('<i', stream.read(4))[0]

    def varint():
        result = shift = 0
        while True:
            byte = stream.read(1)[0]
            result |= (byte & 127) << shift
            if byte < 128:
                return result
            shift += 7

    def char():
        first = stream.read(1)
        size = 1 if first[0] < 128 else 2 if first[0] < 224 else 3
        return (first + stream.read(size - 1)).decode('utf-8')

    assert stream.read(6) == b'XNBw\x05\x00'
    assert integer() == len(data)
    readers = []
    for _ in range(varint()):
        readers.append((stream.read(varint()).decode(), integer()))
    assert varint() == 0
    assert varint() == 1
    prefix = data[:stream.tell()]
    assert varint() == 2
    texture_format, width, height, levels = [integer() for _ in range(4)]
    assert texture_format == 0 and levels == 1
    pixels = stream.read(integer())
    assert len(pixels) == width * height * 4

    def rects():
        assert varint() == 3
        return [struct.unpack('<4i', stream.read(16)) for _ in range(integer())]

    glyphs = rects()
    crops = rects()
    assert varint() == 5
    chars = [char() for _ in range(integer())]
    line_height = integer()
    spacing = struct.unpack('<f', stream.read(4))[0]
    assert varint() == 7
    kernings = [struct.unpack('<3f', stream.read(12)) for _ in range(integer())]
    default = char() if stream.read(1) == b'\x01' else None
    assert stream.tell() == len(data)
    assert len(glyphs) == len(crops) == len(chars) == len(kernings)
    return dict(prefix=prefix, width=width, height=height, pixels=pixels,
                glyphs=glyphs, crops=crops, chars=chars, line_height=line_height,
                spacing=spacing, kernings=kernings, default=default)


if __name__ == '__main__':
    archive = zipfile.ZipFile('work/Version-C-Chinese-Patch-0.6.1-Beta.zip')
    for name in ['c12', 'c22']:
        font = read_font(archive.read(f'data/fonts/{name}.xnb'))
        print(name, 'count', len(font['chars']), 'line', font['line_height'],
              'spacing', font['spacing'], 'default', repr(font['default']))
        print('common crops', Counter(font['crops']).most_common(8))
        print('common kernings', Counter(font['kernings']).most_common(8))
        for ch in ' Agjy中文苹方，。':
            if ch not in font['chars']:
                print(repr(ch), 'absent')
                continue
            i = font['chars'].index(ch)
            print(repr(ch), font['glyphs'][i], font['crops'][i], font['kernings'][i])
