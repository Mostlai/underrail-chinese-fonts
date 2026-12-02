"""Build XNA SpriteFonts with natural font metrics and supersampled glyphs."""

import argparse
import hashlib
import io
import json
import math
from pathlib import Path
import struct
import zipfile

from fontTools.ttLib import TTFont
from PIL import Image, ImageChops, ImageDraw, ImageFont

from inspect_font import read_font


def write_font(font):
    out = io.BytesIO()
    out.write(font['prefix'])
    out.write(b'\x02')
    out.write(struct.pack('<5i', 0, font['width'], font['height'], 1, len(font['pixels'])))
    out.write(font['pixels'])
    for key in ['glyphs', 'crops']:
        out.write(b'\x03' + struct.pack('<i', len(font[key])))
        for rect in font[key]:
            out.write(struct.pack('<4i', *rect))
    out.write(b'\x05' + struct.pack('<i', len(font['chars'])))
    out.write(''.join(font['chars']).encode('utf-8'))
    out.write(struct.pack('<if', font['line_height'], font['spacing']))
    out.write(b'\x07' + struct.pack('<i', len(font['kernings'])))
    for kerning in font['kernings']:
        out.write(struct.pack('<3f', *kerning))
    out.write(b'\x00' if font['default'] is None else b'\x01' + font['default'].encode('utf-8'))
    data = bytearray(out.getvalue())
    struct.pack_into('<i', data, 6, len(data))
    return bytes(data)


def atlas_image(font):
    return Image.frombytes('RGBA', (font['width'], font['height']), font['pixels'])


def make_font(original, path, index, cmap, supersample=4, baselines=(11, 17)):
    size = 13 if original['line_height'] == 16 else 19
    baseline = baselines[0] if size == 13 else baselines[1]
    face = ImageFont.truetype(str(path), size * supersample, index=index)
    old_atlas = atlas_image(original)
    images, crops, fallbacks, kernings = [], [], [], []
    for ch, old_rect, crop, kerning in zip(original['chars'], original['glyphs'],
                                          original['crops'], original['kernings']):
        if ord(ch) not in cmap:
            x, y, w, h = old_rect
            images.append(old_atlas.crop((x, y, x + w, y + h)))
            crops.append(crop)
            kernings.append(kerning)
            fallbacks.append(f'U+{ord(ch):04X}')
            continue
        bounds = face.getbbox(ch, anchor='ls')
        left, top, right, bottom = [math.floor(bounds[0]/supersample), math.floor(bounds[1]/supersample),
                                    math.ceil(bounds[2]/supersample), math.ceil(bounds[3]/supersample)]
        mask = Image.new('L', (max(1, right-left)*supersample, max(1, bottom-top)*supersample))
        ImageDraw.Draw(mask).text((-left*supersample, -top*supersample), ch, font=face, anchor='ls', fill=255)
        mask = mask.resize((max(1, right-left), max(1, bottom-top)), Image.Resampling.LANCZOS)
        advance = face.getlength(ch) / supersample
        ink = mask.getbbox()
        if ink is None:
            images.append(Image.new('RGBA', (1, 1)))
            crops.append(crop)
            kernings.append((0.0, 0.0, advance))
            continue
        mask = mask.crop(ink)
        # Natural bearings avoid squeezing Latin letters into the old font's cells.
        bearing = float(left + ink[0])
        kernings.append((bearing, float(mask.width), advance - bearing - mask.width))
        crops.append((0, baseline + top + ink[1], crop[2], crop[3]))
        # XNA's default AlphaBlend expects premultiplied RGBA.
        images.append(Image.merge('RGBA', (mask, mask, mask, mask)))

    width = 2048
    rects, x, y, row_height = [], 1, 1, 0
    for image in images:
        if x + image.width + 1 > width:
            x, y, row_height = 1, y + row_height + 2, 0
        rects.append((x, y, image.width, image.height))
        x += image.width + 2
        row_height = max(row_height, image.height)
    height = 1 << (y + row_height + 1).bit_length()
    atlas = Image.new('RGBA', (width, height))
    for image, (x, y, _, _) in zip(images, rects):
        atlas.paste(image, (x, y))
    result = dict(original, width=width, height=height, pixels=atlas.tobytes(),
                  glyphs=rects, crops=crops, kernings=kernings)
    return result, dict(pixel_size=size, baseline=baseline, supersample=supersample,
                        natural_advances=True, fallback_characters=fallbacks)


def render_text(font, text, color=(225, 228, 230)):
    atlas = atlas_image(font)
    table = {ch: i for i, ch in enumerate(font['chars'])}
    canvas = Image.new('RGBA', (1200, font['line_height'] * (text.count('\n') + 1) + 32))
    x = y = 0
    first = True
    for ch in text:
        if ch == '\n':
            x, y, first = 0, y + font['line_height'], True
            continue
        i = table.get(ch, table[font['default']])
        a, b, c = font['kernings'][i]
        x += max(a, 0) if first else font['spacing'] + a
        first = False
        sx, sy, w, h = font['glyphs'][i]
        cx, cy, _, _ = font['crops'][i]
        alpha = atlas.crop((sx, sy, sx+w, sy+h)).getchannel('A')
        colored = Image.new('RGBA', (w, h), color + (255,))
        colored.putalpha(alpha)
        canvas.alpha_composite(colored, (round(x + cx), y + cy))
        x += b + c
    return canvas


def verify(original, generated, encoded):
    decoded = read_font(encoded)
    for key in ['chars', 'line_height', 'spacing', 'default']:
        assert decoded[key] == original[key], key
    assert {k: v for k, v in decoded.items() if k != 'prefix'} == {k: v for k, v in generated.items() if k != 'prefix'}
    assert decoded['chars'] == sorted(set(decoded['chars']))
    for x, y, w, h in decoded['glyphs']:
        assert x >= 1 and y >= 1 and w > 0 and h > 0
        assert x + w < decoded['width'] and y + h < decoded['height']
    atlas = atlas_image(decoded)
    r, g, b, a = atlas.split()
    assert ImageChops.difference(r, a).getbbox() is None
    assert ImageChops.difference(g, a).getbbox() is None
    assert ImageChops.difference(b, a).getbbox() is None
    assert all(c in decoded['chars'] for c in '苹方简体中文，。！？0123456789Agjy')
    return decoded


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--patch', type=Path, required=True)
    parser.add_argument('--font', type=Path, required=True)
    parser.add_argument('--index', type=int, default=3)
    parser.add_argument('--supersample', type=int, default=4)
    parser.add_argument('--label', default='苹方简体')
    parser.add_argument('--preview-font', type=Path)
    parser.add_argument('--preview-index', type=int, default=3)
    parser.add_argument('--small-baseline', type=int, default=11)
    parser.add_argument('--large-baseline', type=int, default=17)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    ttf = TTFont(args.font, fontNumber=args.index)
    cmap = ttf.getBestCmap()
    face = ImageFont.truetype(str(args.font), 19, index=args.index)
    patch = zipfile.ZipFile(args.patch)
    names = [name for name in patch.namelist() if name.startswith('data/fonts/') and name.endswith('.xnb')]
    assert len(names) == 73
    unique, manifest = {}, {}
    samples = {}
    for name in names:
        data = patch.read(name)
        digest = hashlib.sha256(data).hexdigest()
        if digest not in unique:
            original = read_font(data)
            assert write_font(original) == data
            generated, info = make_font(original, args.font, args.index, cmap, args.supersample,
                                        (args.small_baseline, args.large_baseline))
            encoded = write_font(generated)
            verify(original, generated, encoded)
            unique[digest] = (encoded, info)
            samples[original['line_height']] = (original, generated)
        encoded, info = unique[digest]
        destination = out / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(encoded)
        manifest[name] = dict(source_sha256=digest, sha256=hashlib.sha256(encoded).hexdigest(), **info)
    report = dict(font=face.getname(), label=args.label, source_font_sha256=hashlib.sha256(args.font.read_bytes()).hexdigest(),
                  source_patch='C Chinese Patch 0.6.1 Beta',
                  file_count=len(names), unique_fonts=len(unique), game_tested=False,
                  verification='XNB round-trip, charset, natural advances, line spacing, atlas bounds and premultiplied alpha',
                  files=manifest)
    (out / 'manifest.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')

    preview = Image.new('RGB', (1100, 1000), '#151a20')
    draw = ImageDraw.Draw(preview)
    preview_font = args.preview_font or args.font
    preview_index = args.preview_index if args.preview_font else args.index
    heading = ImageFont.truetype(str(preview_font), 24, index=preview_index)
    label = ImageFont.truetype(str(preview_font), 17, index=preview_index)
    draw.text((28, 20), f'Underrail · {args.label}字体替换预览', font=heading, fill='#f1e8cf')
    draw.text((28, 60), '从实际 XNB 图集绘制 · 自然字宽 / 4 倍超采样 · 非游戏截图', font=label, fill='#9daab9')
    text = ('地铁余生：任务日志 / 角色属性 / 物品栏\n'
            '苹方简体：潜行、说服、意志、灵能与时间操纵。\n'
            '生命值 125/180  行动点 50  命中率 95%\n'
            '「你好，旅行者！」请选择：交易 / 对话 / 离开。\n'
            'Underrail  Agjy  0123456789  [F5]  +10%')
    y = 108
    for line_height in [16, 22]:
        for title, font in zip(['原汉化字体', args.label], samples[line_height]):
            draw.text((28, y), f'{title} · 行高 {line_height}px', font=label, fill='#d9bb7a')
            y += 28
            rendered = render_text(font, text)
            preview.paste(rendered, (30, y), rendered)
            y += line_height * 5 + 22
    preview.crop((0, 0, 1100, y+10)).save(out / 'preview.png')
    print(json.dumps({k: v for k, v in report.items() if k != 'files'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
