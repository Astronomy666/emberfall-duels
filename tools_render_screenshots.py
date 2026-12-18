#!/usr/bin/env python3
"""Render screenshot scenes for Emberfall Duels with PIL.

Headless Chrome on this machine is blocked by a local policy and the
approval to download a headless-shell build timed out, so the scenes are
drawn here from the same card data / layout / colours as game/index.html.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os

W, H = 1400, 900
OUT = os.path.join(os.path.dirname(__file__), "screenshots")
os.makedirs(OUT, exist_ok=True)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def emoji(draw, xy, text, size=64):
    # NotoColorEmoji only ships a 128px strike; render big then the caller scales via image paste instead.
    img = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    try:
        d.text((8, 8), text, font=ImageFont.truetype(EMOJI, 109), embedded_color=True)
    except Exception:
        d.text((30, 30), text, font=font(SANS, 60), fill=(255, 220, 150, 255))
    img = img.resize((size, size), Image.LANCZOS)
    return img

def paste_emoji(base, center, text, size=64):
    img = emoji(None, None, text, size)
    base.alpha_composite(img, (int(center[0] - size / 2), int(center[1] - size / 2)))

def background():
    img = Image.new("RGB", (W, H), (11, 16, 38))
    px = img.load()
    for y in range(H):
        t = y / H
        r = int(20 + (7 - 20) * t); g = int(26 + (10 - 26) * t); b = int(61 + (28 - 61) * t)
        for x in range(0, W, 4):
            # warm glow top-centre, violet bottom-right, teal bottom-left
            d1 = math.exp(-(((x - 700) / 620) ** 2 + ((y + 90) / 380) ** 2))
            d2 = math.exp(-(((x - 1250) / 560) ** 2 + ((y - 980) / 420) ** 2))
            d3 = math.exp(-(((x - 80) / 480) ** 2 + ((y - 950) / 380) ** 2))
            rr = min(255, int(r + 120 * d1 + 40 * d2))
            gg = min(255, int(g + 62 * d1 + 30 * d2 + 70 * d3))
            bb = min(255, int(b + 18 * d1 + 110 * d2 + 55 * d3))
            for dx in range(4):
                if x + dx < W:
                    px[x + dx, y] = (rr, gg, bb)
    img = img.convert("RGBA")
    d = ImageDraw.Draw(img)
    import random
    random.seed(42)
    for _ in range(140):
        x, y = random.randrange(W), random.randrange(H)
        a = random.randrange(60, 200)
        d.ellipse([x, y, x + 2, y + 2], fill=(255, 240, 200, a))
    return img

def rounded(d, box, radius, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def text_center(d, cx, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)
    return w

CARDS = {
    "Ember Jab": ("🔥", "ATTACK", 1, "Deal 5 damage.", (255, 154, 92)),
    "Cinder Arc": ("☄️", "ATTACK", 2, "Deal 8 damage.", (255, 179, 92)),
    "Pyre Lance": ("🌋", "ATTACK", 3, "Deal 12 damage.", (255, 107, 107)),
    "Spark Bite": ("⚡", "ATTACK", 0, "Deal 3 damage. Free!", (255, 224, 102)),
    "Bark Bulwark": ("🌳", "SHIELD", 1, "Gain 5 shield.", (123, 216, 138)),
    "Stone Mantle": ("🪨", "SHIELD", 2, "Gain 8 shield.", (168, 182, 200)),
    "Dew Blessing": ("💧", "HEAL", 1, "Heal 4 health.", (107, 184, 255)),
    "Moonpetal": ("🌙", "HEAL", 2, "Heal 7 health.", (177, 140, 255)),
    "Owl's Insight": ("👁️", "DRAW", 1, "Draw 2 cards.", (79, 227, 193)),
    "Ember Surge": ("✨", "DRAW", 0, "Draw 1, gain 1 energy.", (255, 217, 61)),
    "Thorn Riposte": ("🌹", "ATTACK", 2, "Deal 6, gain 3 shield.", (255, 143, 171)),
}

def draw_card(base, cx, cy, name, angle=0, scale=1.0, dim=False):
    cw, ch = int(168 * scale), int(236 * scale)
    card = Image.new("RGBA", (cw + 30, ch + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    x0, y0 = 15, 15
    rounded(d, [x0 + 4, y0 + 10, x0 + cw + 4, y0 + ch + 10], 18, (0, 0, 0, 120))
    rounded(d, [x0, y0, x0 + cw, y0 + ch], 18, (246, 231, 190, 255), (185, 138, 62, 255), 3)
    rounded(d, [x0 + 7, y0 + 7, x0 + cw - 7, y0 + ch - 7], 13, None, (185, 138, 62, 110), 2)
    icon, typ, cost, txt, hue = CARDS[name]
    rounded(d, [x0 + 12, y0 + 12, x0 + cw - 12, y0 + int(104*scale)], 12, hue + (255,), (122, 84, 20, 255), 2)
    paste_emoji(card, (x0 + cw / 2, y0 + int(58*scale)), icon, int(72*scale))
    text_center(d, x0 + cw / 2, y0 + int(112*scale), name, font(SERIF, max(11,int(19*scale))), (42, 33, 19, 255))
    text_center(d, x0 + cw / 2, y0 + int(140*scale), "· " + typ + " ·", font(SANS, max(8,int(12*scale))), (138, 106, 42, 255))
    # wrap text
    words, lines, cur = txt.split(), [], ""
    for w in words:
        if d.textlength(cur + " " + w, font=font(SERIF_R, max(10,int(16*scale)))) > cw - 26:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    for i, ln in enumerate(lines):
        text_center(d, x0 + cw / 2, y0 + int(164*scale) + i * int(21*scale), ln, font(SERIF_R, max(10,int(16*scale))), (70, 53, 18, 255))
    # cost orb
    d.ellipse([x0 - 12, y0 - 12, x0 + 30, y0 + 30], fill=(240, 168, 50, 255), outline=(138, 90, 18, 255), width=3)
    text_center(d, x0 + 9, y0 - 6, str(cost), font(SANS, 22), (74, 47, 4, 255))
    if dim:
        card = Image.alpha_composite(card, Image.new("RGBA", card.size, (20, 20, 40, 90)))
    if angle:
        card = card.rotate(angle, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(card, (int(cx - card.width / 2), int(cy - card.height / 2)))

def draw_cardback(base, cx, cy, angle=0):
    cw, ch = 118, 168
    card = Image.new("RGBA", (cw + 24, ch + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    rounded(d, [16, 20, 12 + cw + 4, 12 + ch + 8], 14, (0, 0, 0, 120))
    rounded(d, [12, 12, 12 + cw, 12 + ch], 14, (43, 30, 94, 255), (143, 111, 216, 255), 3)
    rounded(d, [19, 19, 5 + cw, 5 + ch], 10, None, (245, 200, 107, 90), 2)
    for i in range(-ch, cw, 18):
        d.line([12 + i, 12 + ch, 12 + i + ch, 12], fill=(245, 200, 107, 40), width=5)
    d.ellipse([12 + cw/2 - 27, 12 + ch/2 - 27, 12 + cw/2 + 27, 12 + ch/2 + 27],
              fill=(245, 200, 107, 235), outline=(138, 90, 18, 255), width=2)
    text_center(d, 12 + cw / 2, 12 + ch / 2 - 17, "✦", font(SANS, 30), (74, 47, 4, 255))
    if angle:
        card = card.rotate(angle, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(card, (int(cx - card.width / 2), int(cy - card.height / 2)))

def hero_panel(base, x, y, face, name, role, hp, shield, foe=False):
    d = ImageDraw.Draw(base)
    rounded(d, [x, y, x + 232, y + 196], 18, (16, 22, 48, 205), (245, 200, 107, 130), 2)
    paste_emoji(base, (x + 116, y + 44), face, 62)
    d = ImageDraw.Draw(base)
    text_center(d, x + 116, y + 82, name, font(SERIF, 21), (255, 255, 255, 255))
    text_center(d, x + 116, y + 110, role, font(SANS, 11), (203, 189, 147, 255))
    rounded(d, [x + 18, y + 132, x + 214, y + 150], 9, (28, 35, 71, 255), (255, 255, 255, 60), 1)
    frac = hp / 30
    col = (200, 90, 220, 255) if foe else (255, 150, 80, 255)
    if frac > 0:
        rounded(d, [x + 18, y + 132, x + 18 + 196 * frac, y + 150], 9, col)
    text_center(d, x + 116, y + 156, f"♥ {hp} / 30" + (f"    Shield {shield}" if shield else ""),
                font(SERIF, 17), (245, 200, 107, 255))

def topbar(base, rnd, score, deck):
    d = ImageDraw.Draw(base)
    d.text((34, 24), "✦  EMBERFALL DUELS", font=font(SANS, 16), fill=(255, 223, 158, 255))
    x = W - 34
    for label in [f"Deck  {deck}", f"Score  {score}", f"Round  {rnd}"]:
        w = d.textlength(label, font=font(SERIF, 17)) + 36
        rounded(d, [x - w, 16, x, 54], 19, (16, 22, 48, 205), (245, 200, 107, 130), 2)
        text_center(d, x - w / 2, 24, label, font(SERIF, 17), (243, 234, 210, 255))
        x -= w + 12

def battle_scene():
    img = background()
    topbar(img, 4, 420, 13)
    hero_panel(img, 34, 78, "🦉", "NOCTUA", "KEEPER OF THE ASHEN ROOST", 17, 4, foe=True)
    for i in range(4):
        draw_cardback(img, 560 + i * 108, 168, angle=(i - 1.5) * -5)
    d = ImageDraw.Draw(img)
    text_center(d, 1180, 150, "Noctua is", font(SERIF_R, 17), (203, 189, 147, 255))
    text_center(d, 1180, 176, "watching…", font(SERIF_R, 17), (203, 189, 147, 255))
    # arena + log
    rounded(d, [330, 306, 880, 448], 24, (12, 16, 42, 170), (245, 200, 107, 150), 2)
    draw_card(img, 470, 377, "Thorn Riposte", scale=0.55)
    text_center(d, 605, 356, "⚔", font(SANS, 34), (245, 200, 107, 255))
    draw_card(img, 740, 377, "Ember Jab", scale=0.55)
    rounded(d, [906, 306, 1366, 448], 16, (16, 22, 48, 205), (255, 255, 255, 50), 1)
    d.text((930, 326), "YOUR TURN", font=font(SANS, 14), fill=(245, 200, 107, 255))
    for i, ln in enumerate(["You played Ember Jab —", "dealt 5 damage.", "Noctua answered with thorns."]):
        d.text((930, 356 + i * 27), ln, font=font(SERIF_R, 18), fill=(232, 220, 187, 255))
    hero_panel(img, 34, 486, "🦊", "YOU", "EMBER FOX OF THE VALE", 22, 6)
    hand = ["Cinder Arc", "Bark Bulwark", "Owl's Insight", "Spark Bite", "Dew Blessing"]
    for i, name in enumerate(hand):
        draw_card(img, 470 + i * 158, 612 + abs(i - 2) * 12, name, angle=(i - 2) * -4.5)
    # controls
    d = ImageDraw.Draw(img)
    for i in range(3):
        col = (20, 220, 190, 255) if i < 2 else (42, 51, 94, 255)
        d.ellipse([430 + i * 30, 822, 452 + i * 30, 844], fill=col)
    d.text((532, 820), "Energy 2", font=font(SERIF, 19), fill=(243, 234, 210, 255))
    rounded(d, [660, 806, 880, 860], 27, (240, 168, 50, 255), (245, 200, 107, 255), 2)
    text_center(d, 770, 820, "End Turn ⏎", font(SANS, 19), (61, 39, 3, 255))
    rounded(d, [900, 806, 1080, 860], 27, (0, 0, 0, 0), (245, 200, 107, 200), 2)
    text_center(d, 990, 820, "↻ New Duel", font(SANS, 17), (255, 223, 158, 255))
    img.convert("RGB").save(os.path.join(OUT, "2-battle.png"))

def title_scene():
    img = background()
    # faint table behind
    hero_panel(img, 34, 78, "🦉", "NOCTUA", "KEEPER OF THE ASHEN ROOST", 30, 0, foe=True)
    hero_panel(img, 34, 486, "🦊", "YOU", "EMBER FOX OF THE VALE", 30, 0)
    overlay = Image.new("RGBA", (W, H), (6, 8, 24, 165))
    img.alpha_composite(overlay)
    paste_emoji(img, (585, 128), "🦊", 92)
    paste_emoji(img, (700, 128), "⚔️", 72)
    paste_emoji(img, (815, 128), "🦉", 92)
    d = ImageDraw.Draw(img)
    text_center(d, 700, 196, "EMBERFALL", font(SERIF, 96), (245, 200, 107, 255))
    text_center(d, 700, 302, "D U E L S", font(SERIF, 84), (255, 255, 255, 255))
    text_center(d, 700, 416, "A tiny original card duel. Outwit Noctua, keeper of the Ashen Roost —",
                font(SERIF_R, 21), (236, 223, 186, 255))
    text_center(d, 700, 448, "burn, shield, heal and draw your way to victory before the embers go cold.",
                font(SERIF_R, 21), (236, 223, 186, 255))
    rules = [("🃏", ["Play cards from your hand.", "Each costs energy —", "you get 3 every turn."]),
             ("🛡️", ["Shields soak damage first.", "Healing and card draw", "keep you alive."]),
             ("🏆", ["Drop Noctua from 30 ♥", "to zero. If you fall first,", "the roost keeps its secret."])]
    for i, (ic, lines) in enumerate(rules):
        x = 700 + (i - 1) * 300 - 138
        rounded(d, [x, 506, x + 276, 660], 16, (16, 22, 48, 215), (245, 200, 107, 140), 2)
        paste_emoji(img, (x + 138, 544), ic, 48)
        d = ImageDraw.Draw(img)
        for j, ln in enumerate(lines):
            text_center(d, x + 138, 580 + j * 25, ln, font(SERIF_R, 16), (243, 234, 210, 255))
    rounded(d, [500, 696, 900, 766], 35, (240, 168, 50, 255), (245, 200, 107, 255), 2)
    text_center(d, 700, 714, "▶   Begin the Duel", font(SANS, 24), (61, 39, 3, 255))
    text_center(d, 700, 792, "Mouse or keyboard (1–5 to play, Space to end turn) · Runs fully offline",
                font(SERIF_R, 15), (169, 156, 124, 255))
    img.convert("RGB").save(os.path.join(OUT, "1-title.png"))

def end_scene(win=True):
    img = background()
    topbar(img, 7, 1185 if win else 640, 6)
    hero_panel(img, 34, 78, "🦉", "NOCTUA", "KEEPER OF THE ASHEN ROOST", 0 if win else 9, 0, foe=True)
    hero_panel(img, 34, 486, "🦊", "YOU", "EMBER FOX OF THE VALE", 14 if win else 0, 4 if win else 0)
    for i, name in enumerate(["Pyre Lance", "Moonpetal", "Ember Surge"]):
        draw_card(img, 560 + i * 168, 620, name, angle=(i - 1) * -4)
    overlay = Image.new("RGBA", (W, H), (6, 8, 24, 150))
    img.alpha_composite(overlay)
    paste_emoji(img, (640, 140), "🏆" if win else "🦉", 100)
    paste_emoji(img, (765, 140), "🦊" if win else "🌙", 92)
    d = ImageDraw.Draw(img)
    text_center(d, 700, 216, "VICTORY" if win else "DEFEAT", font(SERIF, 104),
                (255, 223, 158, 255) if win else (201, 184, 255, 255))
    sub = ("Noctua bows her feathered head. The embers of the vale are yours — for tonight."
           if win else "The roost falls silent and cold. Noctua keeps her secret… this time.")
    text_center(d, 700, 356, sub, font(SERIF_R, 21), (236, 223, 186, 255))
    stats = [("⭐", "Final score", "1185" if win else "640"),
             ("🔁", "Rounds played", "7"),
             ("❤️", "Your health left", "14" if win else "0")]
    for i, (ic, label, val) in enumerate(stats):
        x = 700 + (i - 1) * 300 - 138
        rounded(d, [x, 420, x + 276, 584], 16, (16, 22, 48, 215), (245, 200, 107, 140), 2)
        paste_emoji(img, (x + 138, 460), ic, 46)
        d = ImageDraw.Draw(img)
        text_center(d, x + 138, 492, label, font(SERIF_R, 17), (243, 234, 210, 255))
        text_center(d, x + 138, 522, val, font(SERIF, 34), (245, 200, 107, 255))
    rounded(d, [500, 626, 900, 696], 35, (240, 168, 50, 255), (245, 200, 107, 255), 2)
    text_center(d, 700, 644, "↻   Duel Again", font(SANS, 24), (61, 39, 3, 255))
    img.convert("RGB").save(os.path.join(OUT, "3-victory.png" if win else "4-defeat.png"))

if __name__ == "__main__":
    title_scene(); battle_scene(); end_scene(True); end_scene(False)
    print("wrote", sorted(os.listdir(OUT)))
