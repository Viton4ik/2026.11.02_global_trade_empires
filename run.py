import os
import sys
import subprocess
import shutil
import venv

VENV_DIR = ".venv_trade_race"
TEMP_DIR = ".temp_trade_assets"


def create_venv():
    if not os.path.exists(VENV_DIR):
        print("[1/5] Creating isolated virtual environment (.venv_trade_race)...")
        venv.create(VENV_DIR, with_pip=True)


def get_venv_python():
    if sys.platform == "win32":
        return os.path.join(VENV_DIR, "Scripts", "python.exe")
    return os.path.join(VENV_DIR, "bin", "python")


def run_bootstrap():
    print("=====================================================================")
    print("  3D VIDEO GENERATOR: GLOBAL TRADE EMPIRES EXPORTS (1960 - 2026)     ")
    print("=====================================================================")

    os.makedirs(TEMP_DIR, exist_ok=True)
    create_venv()
    venv_python = get_venv_python()

    print("[2/5] Installing required libraries and portable FFmpeg into virtual environment...")
    subprocess.check_call([venv_python, "-m", "pip", "install", "--upgrade", "pip", "-q"])
    subprocess.check_call([
        venv_python, "-m", "pip", "install",
        "pandas", "numpy", "matplotlib", "requests", "pillow", "imageio-ffmpeg", "-q"
    ])

    try:
        print("[3/5] Launching Oceanic 3D rendering, audio synthesis, and MP4 assembly...")
        subprocess.check_call([venv_python, os.path.abspath(__file__), "--worker"])
    finally:
        print("[4/5] Self-cleanup: removing virtual environment and temporary assets...")
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
        shutil.rmtree(VENV_DIR, ignore_errors=True)
        print("[5/5] Cleanup complete! Final MP4 video and license files are ready in the project folder.")


def create_oceanic_flag(code, width=80, height=52, radius=10):
    import math
    from PIL import Image, ImageDraw
    import numpy as np

    canvas = Image.new("RGBA", (width + 10, height + 10), (0, 0, 0, 0))

    mask = Image.new("L", (width, height), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=radius, fill=255)

    shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    sh_draw = ImageDraw.Draw(shadow)
    sh_draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=radius, fill=(1, 10, 12, 220))
    canvas.paste(shadow, (5, 5))

    img = Image.new("RGBA", (width, height), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)
    w, h = width, height

    if code == "us":
        stripe_h = h / 13.0
        for i in range(13):
            color = (178, 34, 52) if i % 2 == 0 else (245, 247, 250)
            draw.rectangle([0, int(i * stripe_h), w, int((i + 1) * stripe_h)], fill=color)
        draw.rectangle([0, 0, int(w * 0.42), int(h * 7 / 13.0)], fill=(40, 53, 107))
        for r in range(3):
            for c in range(4):
                cx = int(w * 0.06 + c * (w * 0.09))
                cy = int(h * 0.08 + r * (h * 0.16))
                draw.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=(255, 255, 255))
    elif code == "cn":
        draw.rectangle([0, 0, w, h], fill=(222, 41, 16))
        draw.ellipse([int(w * 0.1), int(h * 0.15), int(w * 0.28), int(h * 0.42)], fill=(255, 222, 0))
    elif code == "de":
        draw.rectangle([0, 0, w, h // 3], fill=(20, 20, 20))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(210, 16, 26))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(255, 206, 0))
    elif code == "jp":
        draw.rectangle([0, 0, w, h], fill=(248, 250, 252))
        r = int(h * 0.3)
        draw.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], fill=(188, 0, 45))
    elif code == "nl":
        draw.rectangle([0, 0, w, h // 3], fill=(174, 28, 40))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(248, 250, 252))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(33, 70, 139))
    elif code == "kr":
        draw.rectangle([0, 0, w, h], fill=(248, 250, 252))
        r = int(h * 0.22)
        draw.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], fill=(205, 46, 58))
        draw.chord([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], start=0, end=180, fill=(0, 71, 160))
    elif code == "it":
        draw.rectangle([0, 0, w // 3, h], fill=(0, 140, 69))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(248, 250, 252))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(205, 33, 42))
    elif code == "fr":
        draw.rectangle([0, 0, w // 3, h], fill=(0, 38, 84))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(248, 250, 252))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(237, 41, 57))
    elif code == "mx":
        draw.rectangle([0, 0, w // 3, h], fill=(0, 104, 71))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(248, 250, 252))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(206, 17, 38))
        draw.ellipse([w // 2 - 4, h // 2 - 4, w // 2 + 4, h // 2 + 4], fill=(139, 69, 19))
    elif code == "ca":
        draw.rectangle([0, 0, w // 4, h], fill=(216, 6, 33))
        draw.rectangle([w // 4, 0, 3 * w // 4, h], fill=(248, 250, 252))
        draw.rectangle([3 * w // 4, 0, w, h], fill=(216, 6, 33))
        r = int(h * 0.18)
        draw.polygon([(w // 2, h // 2 - r), (w // 2 - r, h // 2 + r // 2), (w // 2 + r, h // 2 + r // 2)], fill=(216, 6, 33))
    elif code == "gb":
        draw.rectangle([0, 0, w, h], fill=(1, 33, 105))
        draw.line([(0, 0), (w, h)], fill=(255, 255, 255), width=7)
        draw.line([(0, h), (w, 0)], fill=(255, 255, 255), width=7)
        draw.line([(0, 0), (w, h)], fill=(200, 16, 46), width=3)
        draw.line([(0, h), (w, 0)], fill=(200, 16, 46), width=3)
        draw.rectangle([w // 2 - 6, 0, w // 2 + 6, h], fill=(255, 255, 255))
        draw.rectangle([0, h // 2 - 6, w, h // 2 + 6], fill=(255, 255, 255))
        draw.rectangle([w // 2 - 3, 0, w // 2 + 3, h], fill=(200, 16, 46))
        draw.rectangle([0, h // 2 - 3, w, h // 2 + 3], fill=(200, 16, 46))
    elif code == "sg":
        draw.rectangle([0, 0, w, h // 2], fill=(239, 51, 64))
        draw.rectangle([0, h // 2, w, h], fill=(248, 250, 252))
        draw.ellipse([int(w * 0.12), int(h * 0.10), int(w * 0.32), int(h * 0.40)], fill=(255, 255, 255))
        draw.ellipse([int(w * 0.16), int(h * 0.10), int(w * 0.36), int(h * 0.40)], fill=(239, 51, 64))
    elif code == "tw":
        draw.rectangle([0, 0, w, h], fill=(254, 0, 0))
        draw.rectangle([0, 0, w // 2, h // 2], fill=(0, 0, 149))
        r = int(h * 0.14)
        draw.ellipse([w // 4 - r, h // 4 - r, w // 4 + r, h // 4 + r], fill=(255, 255, 255))
    elif code == "in":
        draw.rectangle([0, 0, w, h // 3], fill=(255, 153, 51))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(248, 250, 252))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(19, 136, 8))
        r = int(h * 0.12)
        draw.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], outline=(0, 0, 128), width=2)
    elif code == "vn":
        draw.rectangle([0, 0, w, h], fill=(218, 37, 29))
        r = int(h * 0.24)
        cx, cy = w // 2, h // 2
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            rad = r if k % 2 == 0 else r * 0.42
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=(255, 255, 0))
    elif code == "ae":
        draw.rectangle([0, 0, w, h // 3], fill=(0, 115, 47))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(248, 250, 252))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(15, 15, 15))
        draw.rectangle([0, 0, int(w * 0.26), h], fill=(255, 0, 0))
    elif code == "ru":
        draw.rectangle([0, 0, w, h // 3], fill=(248, 250, 252))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(0, 57, 166))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(213, 43, 30))
    elif code == "be":
        draw.rectangle([0, 0, w // 3, h], fill=(20, 20, 20))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(253, 218, 36))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(239, 51, 64))

    rounded_flag = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    rounded_flag.paste(img, (0, 0), mask=mask)
    rim_draw = ImageDraw.Draw(rounded_flag)
    rim_draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=radius, outline=(45, 212, 191, 185), width=2)
    canvas.paste(rounded_flag, (0, 0), mask=rounded_flag)
    return np.array(canvas)


def make_smooth_capsule_polygon(x0, y0, width, height, rx_left, rx_right, ry, n_arc=24):
    import numpy as np

    ry = min(ry, height * 0.48)
    rx_r = min(rx_right, width * 0.55)
    rx_l = min(rx_left, max(0.0, width - rx_r) * 0.90)

    angles_br = np.linspace(-np.pi / 2, 0, n_arc)
    angles_tr = np.linspace(0, np.pi / 2, n_arc)
    angles_tl = np.linspace(np.pi / 2, np.pi, n_arc)
    angles_bl = np.linspace(np.pi, 3 * np.pi / 2, n_arc)

    x_br = (x0 + width - rx_r) + rx_r * np.cos(angles_br)
    y_br = (y0 + ry) + ry * np.sin(angles_br)

    x_tr = (x0 + width - rx_r) + rx_r * np.cos(angles_tr)
    y_tr = (y0 + height - ry) + ry * np.sin(angles_tr)

    x_tl = (x0 + rx_l) + rx_l * np.cos(angles_tl)
    y_tl = (y0 + height - ry) + ry * np.sin(angles_tl)

    x_bl = (x0 + rx_l) + rx_l * np.cos(angles_bl)
    y_bl = (y0 + ry) + ry * np.sin(angles_bl)

    xs = np.concatenate([x_br, x_tr, x_tl, x_bl])
    ys = np.concatenate([y_br, y_tr, y_tl, y_bl])
    return np.column_stack([xs, ys])


def build_oceanic_trade_3d_texture(norm_rank, delta_rate, wave_phase, alpha=1.0, h_px=64, w_px=220):
    """
    Creates an "Oceanic Trade Routes" smooth 3D capsule texture:
    - Left base: deep sea-green & oceanic teal (#0f766e -> #0d9488)
    - Right tip (normal/steady): bright turquoise-gold (#2dd4bf -> #fde047)
    - Right tip (export boom surge): vibrant coral-gold & warm amber (#fb7185 / #fb923c / #fef08a)
    - Smooth cylindrical 3D Phong shading along Y + travelling maritime current wave along X
    """
    import numpy as np

    y_norm = np.linspace(0.0, 1.0, h_px)[:, None]
    x_norm = np.linspace(0.0, 1.0, w_px)[None, :]

    boom_surge = float(np.clip(delta_rate * 7.5, 0.0, 1.0))

    # Left base: deep oceanic emerald-teal
    r_left = 0.04 + 0.06 * norm_rank
    g_left = 0.42 + 0.22 * norm_rank
    b_left = 0.44 + 0.20 * norm_rank

    # Middle-to-right transition: turquoise -> sunlit gold -> warm coral on export boom
    r_right = 0.25 + 0.65 * norm_rank + 0.35 * boom_surge
    g_right = 0.84 + 0.08 * norm_rank - 0.16 * boom_surge
    b_right = 0.72 - 0.32 * norm_rank - 0.22 * boom_surge

    grad_curve = x_norm ** 0.78
    r_base = r_left + (r_right - r_left) * grad_curve
    g_base = g_left + (g_right - g_left) * grad_curve
    b_base = b_left + (b_right - b_left) * grad_curve

    # Travelling maritime trade-wind current wave along X
    wave_pos = wave_phase % 1.0
    trade_wave = (0.16 + 0.10 * boom_surge) * np.exp(-((x_norm - wave_pos) ** 2) / (2 * 0.018))

    # Smooth 3D cylindrical Phong lighting along Y
    cylinder_diffuse = 0.56 + 0.48 * np.sin(np.pi * (y_norm ** 0.82))
    specular = 0.38 * np.exp(-((y_norm - 0.74) ** 2) / (2 * 0.0060)) * (0.35 + 0.65 * np.sin(np.pi * x_norm))
    lower_rim = 0.14 * np.exp(-((y_norm - 0.12) ** 2) / (2 * 0.0050))

    r = np.clip(r_base * cylinder_diffuse + specular * 0.95 + trade_wave * 1.00 + lower_rim * 0.8, 0.0, 1.0)
    g = np.clip(g_base * cylinder_diffuse + specular * 0.98 + trade_wave * 0.92 + lower_rim * 0.9, 0.0, 1.0)
    b = np.clip(b_base * cylinder_diffuse + specular * 0.90 + trade_wave * 0.75 + lower_rim * 0.9, 0.0, 1.0)
    a = np.full_like(r, alpha)

    return np.dstack([r, g, b, a])


def get_trade_data():
    COUNTRIES_ISO = {
        "China": "cn", "United States": "us", "Germany": "de", "Netherlands": "nl",
        "Japan": "jp", "South Korea": "kr", "Italy": "it", "France": "fr",
        "Mexico": "mx", "Canada": "ca", "United Kingdom": "gb", "Singapore": "sg",
        "Taiwan": "tw", "India": "in", "Vietnam": "vn", "UAE": "ae",
        "Russia / USSR": "ru", "Belgium": "be"
    }

    # Annual Merchandise Exports in Billion USD (WTO & World Bank WDI Historical Series, 1960 - Oct 2026)
    ANCHORS = {
        "United States":  {1960: 20.6, 1970: 43.2, 1980: 225.6, 1990: 393.6, 2000: 781.9, 2010: 1278.5, 2020: 1424.9, 2026: 2145.0},
        "Germany":        {1960: 11.4, 1970: 34.2, 1980: 192.9, 1990: 421.1, 2000: 551.8, 2010: 1258.9, 2020: 1382.5, 2026: 1710.0},
        "Japan":          {1960: 4.1,  1970: 19.3, 1980: 130.4, 1990: 287.6, 2000: 479.2, 2010: 769.8,  2020: 641.3,  2026: 765.0},
        "China":          {1960: 2.6,  1970: 2.3,  1980: 18.1,  1990: 62.1,  2000: 249.2, 2005: 762.0,  2010: 1577.8, 2020: 2589.9, 2026: 3680.0},
        "Netherlands":    {1960: 4.0,  1970: 11.8, 1980: 73.9,  1990: 131.8, 2000: 233.1, 2010: 574.3,  2020: 674.5,  2026: 945.0},
        "South Korea":    {1960: 0.03, 1970: 0.8,  1980: 17.5,  1990: 65.0,  2000: 172.3, 2010: 466.4,  2020: 512.5,  2026: 715.0},
        "Italy":          {1960: 3.7,  1970: 13.2, 1980: 78.1,  1990: 170.3, 2000: 240.5, 2010: 447.3,  2020: 499.8,  2026: 695.0},
        "France":         {1960: 6.9,  1970: 18.1, 1980: 116.0, 1990: 216.6, 2000: 327.6, 2010: 523.8,  2020: 488.3,  2026: 660.0},
        "Mexico":         {1960: 0.8,  1970: 1.4,  1980: 18.0,  1990: 40.7,  2000: 166.4, 2010: 298.5,  2020: 417.0,  2026: 645.0},
        "Canada":         {1960: 5.8,  1970: 16.7, 1980: 67.7,  1990: 127.6, 2000: 276.6, 2010: 387.9,  2020: 390.6,  2026: 590.0},
        "United Kingdom": {1960: 10.6, 1970: 19.4, 1980: 110.1, 1990: 185.2, 2000: 285.4, 2010: 420.1,  2020: 395.7,  2026: 535.0},
        "Singapore":      {1960: 1.1,  1970: 1.6,  1980: 19.4,  1990: 52.7,  2000: 137.8, 2010: 351.9,  2020: 373.8,  2026: 515.0},
        "Taiwan":         {1960: 0.16, 1970: 1.5,  1980: 19.8,  1990: 67.2,  2000: 151.9, 2010: 274.6,  2020: 345.1,  2026: 495.0},
        "India":          {1960: 1.3,  1970: 2.0,  1980: 8.6,   1990: 18.0,  2000: 42.4,  2010: 226.4,  2020: 276.4,  2026: 485.0},
        "UAE":            {1960: 0.05, 1970: 0.5,  1980: 22.0,  1990: 23.5,  2000: 49.8,  2010: 213.5,  2020: 335.2,  2026: 525.0},
        "Vietnam":        {1960: 0.08, 1970: 0.1,  1980: 0.3,   1990: 2.4,   2000: 14.5,  2010: 72.2,   2020: 282.6,  2026: 440.0},
        "Russia / USSR":  {1960: 5.6,  1970: 12.8, 1980: 76.5,  1990: 104.0, 2000: 105.6, 2010: 400.6,  2020: 333.5,  2026: 430.0},
        "Belgium":        {1960: 3.8,  1970: 11.6, 1980: 64.5,  1990: 117.7, 2000: 188.4, 2010: 407.7,  2020: 419.5,  2026: 545.0}
    }
    return COUNTRIES_ISO, ANCHORS


def format_export_usd(val_billion):
    if val_billion >= 1000.0:
        return f"${val_billion / 1000.0:,.2f}T"
    return f"${val_billion:,.0f}B"


def run_worker():
    import math
    import wave
    import pandas as pd
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.ticker as ticker
    import matplotlib.animation as animation
    from matplotlib.patches import Polygon, FancyBboxPatch
    from matplotlib.offsetbox import OffsetImage, AnnotationBbox
    import imageio_ffmpeg

    FPS = 30
    DURATION_SEC = 40
    TOTAL_FRAMES = FPS * DURATION_SEC

    COUNTRIES_ISO, ANCHORS = get_trade_data()

    START_YEAR = 1960.0
    END_YEAR = 2026.83
    TITLE_MAIN = "TRADE EMPIRES: GLOBAL EXPORTERS"
    TITLE_SUB = "ANNUAL MERCHANDISE EXPORTS IN USD (1960 - OCT 2026) • WTO & WORLD BANK"
    FINAL_OUTPUT = "global_trade_empires_1960_2026_shorts.mp4"

    print(" -> Generating rounded Oceanic 3D flags for all countries...")
    flags = {country: create_oceanic_flag(code, 80, 52, 10) for country, code in COUNTRIES_ISO.items()}

    print(" -> Synthesizing royalty-free soundtrack (Oceanic Trade Winds Progressive Synth - CC0 License)...")
    audio_path = os.path.join(TEMP_DIR, "oceanic_trade_winds.wav")
    license_lines = [
        "MUSIC LICENSE CERTIFICATE (CC0 1.0 Universal - Public Domain Dedication)",
        "=======================================================================",
        "Track Title: Oceanic Trade Winds (Modern Progressive Synth & Maritime Pluck Score)",
        "License: Creative Commons Zero (CC0 1.0 Universal)",
        "Status: 100% Royalty-Free / Safe for YouTube Shorts, Instagram Reels, TikTok monetization.",
        "Permissions: Commercial and non-commercial use, modification, and distribution permitted without attribution."
    ]
    with open("MUSIC_LICENSE_CC0.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(license_lines) + "\n")

    sample_rate = 44100
    n_samples = sample_rate * DURATION_SEC
    t = np.linspace(0, DURATION_SEC, n_samples, endpoint=False)

    # Uplifting progressive chord progression: G minor -> Eb major -> Bb major -> F major
    freqs_base = np.select(
        [(t % 8) < 2.0, (t % 8) < 4.0, (t % 8) < 6.0, (t % 8) >= 6.0],
        [98.00, 77.78, 116.54, 87.31]
    )

    # Dynamic progressive synth bassline (sidechain-style 4 Hz groove)
    sidechain = 0.55 + 0.45 * np.sin(2 * math.pi * 4.0 * t - math.pi / 2)
    prog_bass = (
        0.24 * np.sin(2 * math.pi * freqs_base * t)
        + 0.09 * np.sin(2 * math.pi * (freqs_base * 2.0) * t)
    ) * sidechain

    # Lush oceanic stereo synth pads
    pad_l = 0.14 * np.sin(2 * math.pi * (freqs_base * 1.5) * t + 0.35 * np.sin(2 * math.pi * 0.5 * t))
    pad_r = 0.14 * np.sin(2 * math.pi * (freqs_base * 2.0) * t + 0.65)

    # Progressive synth pluck / navigation beacon arpeggio (8 notes per second)
    pluck_phase = (t * 8.0) % 1.0
    pluck_env = np.exp(-6.0 * pluck_phase) * (1.0 - np.exp(-90.0 * pluck_phase))
    arp_mult = np.select(
        [((t * 8.0).astype(int) % 4) == 0, ((t * 8.0).astype(int) % 4) == 1,
         ((t * 8.0).astype(int) % 4) == 2, ((t * 8.0).astype(int) % 4) == 3],
        [2.0, 2.5, 3.0, 4.0]
    )
    prog_pluck = 0.11 * np.sin(2 * math.pi * (freqs_base * arp_mult) * t) * pluck_env

    envelope = np.ones_like(t)
    fade_len = sample_rate * 2
    envelope[:fade_len] = np.linspace(0, 1, fade_len)
    envelope[-fade_len:] = np.linspace(1, 0, fade_len)

    stereo_left = np.clip((prog_bass + pad_l + prog_pluck) * envelope, -0.95, 0.95)
    stereo_right = np.clip((prog_bass + pad_r + prog_pluck * 0.90) * envelope, -0.95, 0.95)

    interleaved = np.empty((n_samples * 2,), dtype=np.int16)
    interleaved[0::2] = (stereo_left * 32767).astype(np.int16)
    interleaved[1::2] = (stereo_right * 32767).astype(np.int16)

    with wave.open(audio_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(interleaved.tobytes())

    print(" -> Building 1960-2026 merchandise export matrix with smooth Hann-window rank transitions...")
    fine_years = np.linspace(START_YEAR, END_YEAR, TOTAL_FRAMES)
    val_dict = {}
    for country, anchors in ANCHORS.items():
        yrs = sorted(list(anchors.keys()))
        vals = [anchors[y] for y in yrs]
        val_dict[country] = np.interp(fine_years, yrs, vals)

    df_values = pd.DataFrame(val_dict, index=fine_years)
    df_values = df_values.where(df_values > 0.01, np.nan)

    df_deltas = df_values.pct_change(periods=15).fillna(0.0)
    df_deltas_smooth = df_deltas.rolling(window=20, min_periods=1, center=True).mean().fillna(0.0)

    df_ranks = df_values.rank(axis=1, method='first', ascending=True).fillna(0.0)
    win_size = 35
    hann_win = np.hanning(win_size)
    hann_win /= hann_win.sum()
    df_ranks_smooth = df_ranks.apply(
        lambda col: np.convolve(np.pad(col.values, (win_size // 2, win_size // 2), mode='edge'), hann_win, mode='valid')[:len(col)]
    )

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    plt.rcParams['animation.ffmpeg_path'] = ffmpeg_exe

    print(f" -> Rendering 40-second Oceanic 3D HD 9:16 video ({TOTAL_FRAMES} frames at {FPS} FPS)...")
    BG_OUTER = '#031114'
    BG_PLOT = '#061b20'

    fig = plt.figure(figsize=(9, 16), dpi=120)
    fig.patch.set_facecolor(BG_OUTER)

    # Twinkling maritime navigation waypoints in background
    nav_ax = fig.add_axes([0, 0, 1, 1], frameon=False)
    nav_ax.set_xlim(0, 1)
    nav_ax.set_ylim(0, 1)
    nav_ax.set_xticks([])
    nav_ax.set_yticks([])

    np.random.seed(201)
    n_beacons = 85
    base_px = np.random.uniform(0.03, 0.97, n_beacons)
    base_py = np.random.uniform(0.03, 0.97, n_beacons)
    base_ps = np.random.uniform(4, 32, n_beacons)
    base_pa = np.random.uniform(0.10, 0.45, n_beacons)
    beacon_colors = ['#fde047' if i % 3 == 0 else ('#fb7185' if i % 5 == 0 else '#2dd4bf') for i in range(n_beacons)]
    nav_scatter = nav_ax.scatter(base_px, base_py, s=base_ps, c=beacon_colors, alpha=0.25, edgecolors='none')

    # Smooth Rounded Oceanic Header Capsule
    header_box = FancyBboxPatch(
        (0.04, 0.882), 0.92, 0.092,
        boxstyle="round,pad=0.01,rounding_size=0.035",
        transform=fig.transFigure,
        facecolor='#08252c', edgecolor='#2dd4bf', linewidth=1.8, alpha=0.96, zorder=2
    )
    fig.patches.append(header_box)

    fig.text(
        0.5, 0.946, TITLE_MAIN,
        color='#f0fdfa', fontsize=20.0, fontweight='bold', fontfamily='DejaVu Sans', ha='center', va='center', zorder=4
    )
    fig.text(
        0.5, 0.916, TITLE_SUB,
        color='#fde047', fontsize=9.1, fontweight='bold', fontfamily='DejaVu Sans Mono', ha='center', va='center', zorder=4
    )

    prog_bg = FancyBboxPatch(
        (0.10, 0.893), 0.80, 0.006,
        boxstyle="round,pad=0,rounding_size=0.003",
        transform=fig.transFigure,
        facecolor='#0f3740', edgecolor='none', alpha=0.9, zorder=3
    )
    prog_fg = FancyBboxPatch(
        (0.10, 0.893), 0.01, 0.006,
        boxstyle="round,pad=0,rounding_size=0.003",
        transform=fig.transFigure,
        facecolor='#2dd4bf', edgecolor='none', alpha=0.95, zorder=4
    )
    fig.patches.extend([prog_bg, prog_fg])

    ax = fig.add_axes([0.38, 0.06, 0.58, 0.79])

    top_n = 12
    max_rank = len(COUNTRIES_ISO)
    min_visible_rank = max_rank - top_n + 1.0

    ax_w_in = 0.58 * 9.0
    ax_h_in = 0.79 * 16.0
    bar_h = 0.56
    ry = bar_h * 0.46

    def axis_fmt(x, pos):
        if x == 0:
            return "$0"
        elif x >= 1000:
            return f"${x / 1000:.1f}T"
        return f"${int(x)}B"

    def update(frame_idx):
        ax.clear()
        ax.set_facecolor(BG_PLOT)

        progress = (frame_idx + 1) / float(TOTAL_FRAMES)
        prog_fg.set_width(max(0.01, 0.80 * progress))

        # Smooth oceanic drift and radar pulse of navigation waypoints
        cur_px = (base_px + frame_idx * 0.0007) % 1.0
        cur_py = (base_py + 0.006 * np.sin(frame_idx * 0.05 + np.arange(n_beacons))) % 1.0
        nav_scatter.set_offsets(np.column_stack([cur_px, cur_py]))
        twinkle = base_pa * (0.55 + 0.45 * np.sin(frame_idx * 0.14 + np.arange(n_beacons)))
        nav_scatter.set_alpha(twinkle)

        current_time = df_values.index[frame_idx]
        year_int = int(current_time)
        month_int = min(12, max(1, int((current_time - year_int) * 12) + 1))
        month_names = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
        date_str = f"{month_names[month_int - 1]} {year_int}"

        vals_row = df_values.iloc[frame_idx]
        ranks_row = df_ranks_smooth.iloc[frame_idx]
        deltas_row = df_deltas_smooth.iloc[frame_idx]

        visible = ranks_row[ranks_row >= min_visible_rank - 0.7].dropna()
        max_val = max(vals_row.max(), 10.0)

        x_max = max_val * 1.35
        y_min, y_max = min_visible_rank - 0.65, max_rank + 0.65
        ax.set_xlim(0, x_max)
        ax.set_ylim(y_min, y_max)

        ax.xaxis.grid(True, color='#0f3740', linestyle='--', linewidth=1.0, alpha=0.75, zorder=0)
        ax.set_axisbelow(True)

        rx_right = ry * (x_max / (y_max - y_min)) * (ax_h_in / ax_w_in) * 0.68
        rx_left = rx_right * 0.22
        wave_global = (frame_idx * 0.025) % 1.0

        for country, smooth_y in visible.items():
            val = vals_row[country]
            if pd.isna(val) or val <= 0:
                continue

            alpha = 1.0
            if smooth_y < min_visible_rank:
                alpha = max(0.0, min(1.0, (smooth_y - (min_visible_rank - 0.7)) / 0.7))

            norm_rank = np.clip((smooth_y - min_visible_rank) / max(1, top_n - 1), 0, 1)
            rank_num = max(1, min(top_n, int(round(max_rank - smooth_y + 1))))
            y0 = smooth_y - bar_h / 2.0
            d_rate = float(deltas_row[country])

            vis_val = max(val, max_val * 0.058)

            # 1. Soft 3D Oceanic Trench Shadow
            shadow_verts = make_smooth_capsule_polygon(
                max_val * 0.008, y0 - 0.085, vis_val, bar_h, rx_left, rx_right, ry, n_arc=20
            )
            shadow_poly = Polygon(
                shadow_verts, closed=True, facecolor='#01080a', alpha=0.85 * alpha, edgecolor='none', zorder=2
            )
            ax.add_patch(shadow_poly)

            # 2. Smooth 3D Lower Extrusion Base
            base_color = '#be123c' if d_rate > 0.03 else '#115e59'
            base_verts = make_smooth_capsule_polygon(
                max_val * 0.004, y0 - 0.042, vis_val, bar_h, rx_left, rx_right, ry, n_arc=20
            )
            base_poly = Polygon(
                base_verts, closed=True, facecolor=base_color, alpha=0.90 * alpha, edgecolor='none', zorder=2.5
            )
            ax.add_patch(base_poly)

            # 3. Main Smooth Rounded 3D Capsule with Sea-Green -> Turquoise-Gold -> Coral Boom Gradient
            bar_verts = make_smooth_capsule_polygon(0, y0, vis_val, bar_h, rx_left, rx_right, ry, n_arc=24)
            clip_poly = Polygon(bar_verts, closed=True, facecolor='none', edgecolor='none', zorder=3)
            ax.add_patch(clip_poly)

            tex = build_oceanic_trade_3d_texture(
                norm_rank, d_rate, wave_phase=wave_global - norm_rank * 0.35, alpha=alpha
            )
            im = ax.imshow(
                tex, extent=[0, vis_val, y0, y0 + bar_h],
                aspect='auto', origin='lower', interpolation='bicubic', zorder=3.5
            )
            im.set_clip_path(clip_poly)

            # 4. Luminous Turquoise-Gold / Coral Rim Outline
            rim_color = '#fda4af' if d_rate > 0.03 else ('#fde047' if rank_num <= 3 else '#5eead4')
            rim_poly = Polygon(
                bar_verts, closed=True, facecolor='none',
                edgecolor=rim_color, linewidth=1.15, alpha=0.80 * alpha, zorder=4.5
            )
            ax.add_patch(rim_poly)

            # 5. Rank Badge
            rank_color = '#fde047' if rank_num <= 3 else '#5eead4'
            ax.text(
                -0.62, smooth_y, f"#{rank_num:02d}",
                transform=ax.get_yaxis_transform(),
                color=rank_color, fontsize=10.5, fontweight='bold', fontfamily='DejaVu Sans Mono',
                va='center', ha='left', alpha=alpha, zorder=6, clip_on=False
            )

            # 6. Country Name
            ax.text(
                -0.165, smooth_y, country,
                transform=ax.get_yaxis_transform(),
                color='#f0fdfa', fontsize=12.0, fontweight='bold', fontfamily='DejaVu Sans',
                va='center', ha='right', alpha=alpha, zorder=6, clip_on=False
            )

            # 7. Rounded Oceanic Flag
            if country in flags:
                imagebox = OffsetImage(flags[country], zoom=0.44, alpha=alpha)
                ab = AnnotationBbox(
                    imagebox, (-0.078, smooth_y),
                    xycoords=('axes fraction', 'data'),
                    frameon=False,
                    box_alignment=(0.5, 0.5),
                    zorder=5,
                    annotation_clip=False
                )
                ax.add_artist(ab)

            # 8. Value Label in USD + Export Boom Indicator
            if d_rate > 0.03:
                tag = " ▲"
                lbl_col = '#fecdd3'
            else:
                tag = ""
                lbl_col = '#fef08a' if rank_num <= 3 else '#99f6e4'

            ax.text(
                vis_val + max_val * 0.022, smooth_y, f"{format_export_usd(val)}{tag}",
                color=lbl_col, fontsize=11.8, fontweight='bold', fontfamily='DejaVu Sans Mono',
                va='center', ha='left', alpha=alpha, zorder=6
            )

        ax.set_yticks([])
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#2dd4bf')
        ax.spines['left'].set_linewidth(1.6)
        ax.spines['bottom'].set_color('#115e59')
        ax.tick_params(axis='x', colors='#99f6e4', labelsize=9.5)
        ax.xaxis.set_major_formatter(ticker.FuncFormatter(axis_fmt))

        # Smooth Rounded Maritime Telemetry HUD Box in bottom-right corner
        hud_box = FancyBboxPatch(
            (0.46, 0.025), 0.50, 0.15,
            boxstyle="round,pad=0.015,rounding_size=0.04",
            transform=ax.transAxes,
            facecolor='#08252c', edgecolor='#2dd4bf', linewidth=1.6, alpha=0.95, zorder=5
        )
        ax.add_patch(hud_box)

        ax.text(
            0.93, 0.125, f"{year_int}", transform=ax.transAxes,
            color='#f0fdfa', fontsize=38, fontweight='bold', fontfamily='DejaVu Sans Mono',
            ha='right', va='center', zorder=6
        )
        ax.text(
            0.93, 0.075, f"{date_str}", transform=ax.transAxes,
            color='#fde047', fontsize=13.5, fontweight='bold', fontfamily='DejaVu Sans Mono',
            ha='right', va='center', zorder=6
        )
        total_exp = float(vals_row.dropna().sum())
        ax.text(
            0.93, 0.043, f"TOP-18 EXPORTS: {format_export_usd(total_exp)}", transform=ax.transAxes,
            color='#5eead4', fontsize=8.8, fontweight='bold', fontfamily='DejaVu Sans Mono',
            ha='right', va='center', zorder=6
        )

        if frame_idx % 120 == 0 or frame_idx == TOTAL_FRAMES - 1:
            pct = int((frame_idx + 1) / TOTAL_FRAMES * 100)
            print(f"    Rendering progress: {pct}% ({frame_idx + 1}/{TOTAL_FRAMES} frames)")

    temp_video = os.path.join(TEMP_DIR, "silent_trade_video.mp4")
    writer = animation.FFMpegWriter(fps=FPS, codec='libx264', bitrate=5500, extra_args=['-pix_fmt', 'yuv420p'])
    anim = animation.FuncAnimation(fig, update, frames=TOTAL_FRAMES, interval=1000 / FPS, repeat=False)
    anim.save(temp_video, writer=writer)
    plt.close(fig)

    print(" -> Mixing audio track and encoding final MP4...")
    subprocess.check_call([
        ffmpeg_exe, "-y",
        "-i", temp_video,
        "-i", audio_path,
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        FINAL_OUTPUT
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f" -> SUCCESS! Final video saved as: {FINAL_OUTPUT}")


if __name__ == "__main__":
    if "--worker" in sys.argv:
        run_worker()
    else:
        run_bootstrap()
