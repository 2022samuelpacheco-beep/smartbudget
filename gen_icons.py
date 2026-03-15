#!/usr/bin/env python3
"""Generate PNG icons for the PWA using only stdlib."""
import struct, zlib, base64, os

def make_png(size):
    """Create a simple PNG icon programmatically."""
    # Colors
    bg = (11, 15, 26)        # #0B0F1A
    accent = (78, 255, 168)  # #4EFFA8
    
    pixels = []
    cx = size // 2
    cy = size // 2
    r_outer = int(size * 0.42)
    r_inner = int(size * 0.26)
    stroke = max(2, size // 48)
    
    for y in range(size):
        row = []
        for x in range(size):
            dx = x - cx
            dy = y - cy
            dist = (dx*dx + dy*dy) ** 0.5
            
            # Rounded square background
            pad = int(size * 0.08)
            in_bg = (pad <= x < size-pad and pad <= y < size-pad)
            
            # Circle ring
            in_ring = (r_inner - stroke <= dist <= r_outer)
            
            # Dollar sign vertical bar
            bar_w = max(2, size // 24)
            bar_h = int(size * 0.38)
            in_vbar = (cx - bar_w <= x <= cx + bar_w and
                       cy - bar_h//2 <= y <= cy + bar_h//2)
            
            # Dollar sign top curve (simplified as rect)
            curve_h = max(2, size//20)
            in_top = (cx - r_inner//2 <= x <= cx + r_inner//2 and
                      cy - r_inner//2 - curve_h <= y <= cy - r_inner//2 + curve_h)
            in_bot = (cx - r_inner//2 <= x <= cx + r_inner//2 and
                      cy + r_inner//2 - curve_h <= y <= cy + r_inner//2 + curve_h)
            
            if in_ring or in_vbar or in_top or in_bot:
                row.extend(accent)
                row.append(255)
            elif in_bg:
                # subtle gradient: blend bg with slightly lighter
                blend = min(255, bg[0] + int(15 * (1 - dist/size)))
                row.extend([blend, bg[1] + 5, bg[2] + 15])
                row.append(255)
            else:
                row.extend(bg)
                row.append(255)
        pixels.append(bytes(row))
    
    def pack_chunk(tag, data):
        c = zlib.crc32(tag + data) & 0xffffffff
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', c)
    
    ihdr = struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0)
    
    raw = b''
    for row in pixels:
        raw += b'\x00' + row
    compressed = zlib.compress(raw, 9)
    
    png = b'\x89PNG\r\n\x1a\n'
    png += pack_chunk(b'IHDR', ihdr)
    png += pack_chunk(b'IDAT', compressed)
    png += pack_chunk(b'IEND', b'')
    return png

os.makedirs('icons', exist_ok=True)
for size in [192, 512]:
    with open(f'icons/icon-{size}.png', 'wb') as f:
        f.write(make_png(size))
    print(f'Generated icon-{size}.png')
