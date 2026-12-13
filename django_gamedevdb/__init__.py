"""Django helpers for GameDevDB (https://gamedevdb.com)."""
import math

BPP = {
    "rgba8": 32.0,
    "bc1": 4.0,
    "bc3": 8.0,
    "bc7": 8.0,
    "astc_4x4": 8.0,
    "astc_6x6": 3.56,
    "astc_8x8": 2.0,
}

def texture_vram_bytes(width: int, height: int, fmt: str = "bc7", with_mipmaps: bool = True) -> int:
    bpp = BPP.get(fmt.lower(), 32.0)
    b = width * height * bpp / 8.0
    if with_mipmaps:
        b *= 4.0 / 3.0
    return math.ceil(b)
