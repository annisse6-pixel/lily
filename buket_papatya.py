"""Buket papatya (daisy) dari huruf-huruf pigmen di latar hitam.
Tangkai tumbuh naik, kelopak mekar, pita satin muncul, ada kilau bintang.
Jalankan: python buket_papatya.py
Butuh: pip install pygame
Klik / SPASI untuk mengulang, ESC keluar.
"""
import math, random
import pygame

random.seed(7)
LEBAR, TINGGI = 720, 960
SIMPUL = (360, 640)          # titik ikatan buket
KATA = {                     # huruf pembentuk tiap bagian
    "kelopak": "daisybloom",
    "tengah": "sunlight",
    "tangkai": "stem",
    "daun": "leaf",
    "pita": "satinribbon",
}
WARNA = {
    "kelopak": (250, 247, 240),
    "tengah": (255, 196, 24),
    "tangkai": (100, 142, 48),
    "daun": (68, 126, 46),
    "pita": (226, 166, 116),
}

# posisi bunga: (x, y, ukuran)
BUNGA = [
    (360, 300, 86), (240, 360, 74), (485, 360, 74), (300, 205, 70),
    (430, 200, 72), (165, 470, 62), (560, 470, 62), (360, 455, 80),
    (255, 520, 58), (470, 520, 58), (180, 300, 54), (545, 300, 54),
]

def buat_target():
    """Titik-titik huruf yang membentuk buket: (x, y, bagian, tunda_muncul)."""
    titik = []
    # tangkai: garis dari tiap bunga ke simpul, lalu turun ke bawah
    for bx, by, _ in BUNGA:
        langkah = 80
        for i in range(langkah):
            t = i / langkah
            x = bx + (SIMPUL[0] - bx) * t + math.sin(t * 3) * 6
            y = by + (SIMPUL[1] - by) * t
            titik.append((x + random.uniform(-3, 3), y, "tangkai", t * 0.9, random.uniform(0.75, 1.1)))
    for i in range(60):  # batang bawah simpul
        t = i / 60
        titik.append((SIMPUL[0] + random.uniform(-16, 16) * (1 - t * 0.4),
                      SIMPUL[1] + t * 230, "tangkai", 0.7 + t * 0.5, random.uniform(0.7, 1.05)))
    # daun
    for cx, cy, sudut in [(300, 585, -2.6), (425, 585, -0.5), (320, 700, -2.9), (405, 715, -0.25)]:
        for i in range(220):
            t = random.random()
            lebar = math.sin(t * math.pi) * 26
            x = cx + math.cos(sudut) * 105 * t + random.uniform(-lebar, lebar) * 0.5
            y = cy + math.sin(sudut) * 105 * t + random.uniform(-lebar, lebar) * 0.5
            titik.append((x, y, "daun", 0.8 + t * 0.5, 0.65 + t * 0.55))
    # bunga daisy: kelopak putih mengelilingi tengah kuning
    for bx, by, ukuran in BUNGA:
        for lapis, (jumlah, panjang) in enumerate([(21, 1.0), (17, 0.82), (11, 0.6)]):
            for p in range(jumlah):
                a = p / jumlah * math.tau + lapis * 0.35
                for i in range(16):
                    t = 0.35 + i / 16 * 0.65
                    r = ukuran * panjang * t
                    lebar = math.sin((t - 0.35) / 0.65 * math.pi) * ukuran * 0.09
                    x = bx + math.cos(a) * r + random.uniform(-lebar, lebar)
                    y = by + math.sin(a) * r * 0.92 + random.uniform(-lebar, lebar)
                    cahaya = 0.72 + t * 0.38 + math.cos(a - 2.2) * 0.12
                    titik.append((x, y, "kelopak", 1.0 + t * 0.8 + random.uniform(0, 0.3), cahaya))
        for i in range(320):  # tengah kuning
            a = random.uniform(0, math.tau); r = ukuran * 0.34 * math.sqrt(random.random())
            titik.append((bx + math.cos(a) * r, by + math.sin(a) * r * 0.9,
                          "tengah", 1.3 + random.uniform(0, 0.4),
                          0.55 + (r / (ukuran * 0.34)) * 0.65))
    # pita satin: dua lingkaran + dua ekor
    for arah in (-1, 1):
        for i in range(520):
            t = random.random(); a = random.uniform(0, math.tau)
            x = SIMPUL[0] + arah * (34 + t * 78) + math.cos(a) * 16
            y = SIMPUL[1] + math.sin(a) * 30 * (0.4 + t * 0.6) - t * 8
            titik.append((x, y, "pita", 1.9 + t * 0.5, 0.78 + abs(math.sin(t * 9)) * 0.42))
        for i in range(420):
            t = random.random()
            x = SIMPUL[0] + arah * (14 + t * 58) + random.uniform(-13, 13)
            y = SIMPUL[1] + 16 + t * 120
            titik.append((x, y, "pita", 2.1 + t * 0.6, 0.75 + abs(math.sin(t * 7)) * 0.4))
    for i in range(160):  # simpul pita
        a = random.uniform(0, math.tau); r = 15 * math.sqrt(random.random())
        titik.append((SIMPUL[0] + math.cos(a) * r, SIMPUL[1] + math.sin(a) * r, "pita", 1.85, 0.95))
    return titik

pygame.init()
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Buket Papatya")
jam = pygame.time.Clock()
font = pygame.font.SysFont("consolas,couriernew,monospace", 11, bold=True)

# siapkan gambar huruf per bagian (sekali saja, biar ringan)
GLYPH = {}
for bagian, kata in KATA.items():
    GLYPH[bagian] = []
    for tingkat in range(10):  # 10 tingkat cahaya, dari gelap ke terang
        faktor = 0.5 + tingkat * 0.085
        warna = tuple(max(0, min(255, int(c * faktor))) for c in WARNA[bagian])
        GLYPH[bagian].append([font.render(h, True, warna) for h in kata])
kilau_font = pygame.font.SysFont("consolas,monospace", 14, bold=True)
KILAU = [kilau_font.render(h, True, (255, 240, 212)) for h in "*+"]

def buat_pigmen():
    pigmen = []
    for tx, ty, bagian, tunda, cahaya in buat_target():
        pigmen.append({
            "sx": tx + random.uniform(-260, 260),       # mulai menyebar
            "sy": ty + random.uniform(180, 520),        # dari bawah, naik
            "tx": tx, "ty": ty, "bagian": bagian, "tunda": tunda,
            "huruf": random.randrange(len(KATA[bagian])),
            "tingkat": max(0, min(9, int((cahaya - 0.5) / 0.085))),
            "goyang": random.uniform(0, math.tau),
        })
    return pigmen

pigmen = buat_pigmen()
bintang = [(random.uniform(30, LEBAR-30), random.uniform(30, TINGGI-30),
            random.uniform(0, math.tau)) for _ in range(70)]
mulai = pygame.time.get_ticks() / 1000
jalan = True
while jalan:
    for e in pygame.event.get():
        if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
            jalan = False
        if e.type == pygame.MOUSEBUTTONDOWN or (e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE):
            pigmen = buat_pigmen()
            mulai = pygame.time.get_ticks() / 1000
    t = pygame.time.get_ticks() / 1000 - mulai
    layar.fill((0, 0, 0))
    for p in pigmen:
        k = max(0.0, min(1.0, (t - p["tunda"]) / 1.6))
        if k <= 0:
            continue
        k = 1 - (1 - k) ** 3
        goyang = (1 - k) * 10 * math.sin(t * 2.5 + p["goyang"]) \
                 + k * 1.6 * math.sin(t * 1.2 + p["goyang"])   # ayunan lembut setelah jadi
        x = p["sx"] + (p["tx"] - p["sx"]) * k + goyang
        y = p["sy"] + (p["ty"] - p["sy"]) * k
        layar.blit(GLYPH[p["bagian"]][p["tingkat"]][p["huruf"]], (x, y))
    if t > 2.6:  # kilau bintang setelah buket jadi
        for i, (x, y, fase) in enumerate(bintang):
            if math.sin(t * 2.2 + fase) > 0.55:
                layar.blit(KILAU[i % 2], (x, y))
    pygame.display.flip()
    jam.tick(60)
pygame.quit()
