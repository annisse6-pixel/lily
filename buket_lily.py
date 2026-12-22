"""Bucket bunga lily realistis dari pigmen huruf berwarna,
perlahan terbentuk sementara kupu-kupu terbang mengitari.
Jalankan: python buket_lily.py
Butuh: pip install pygame pillow
Klik / SPASI mengulang, ESC keluar.
"""
import math, os, random
import pygame
from PIL import Image

random.seed(11)
FOLDER = os.path.dirname(os.path.abspath(__file__))
LEBAR, TINGGI = 720, 960
JUMLAH = 26000
KATA = "lilybloompetal"

# --- titik pigmen diambil dari foto bucket lily asli ---
gambar = Image.open(os.path.join(FOLDER, "lily_asli.jpg")).convert("RGB")
gambar.thumbnail((LEBAR - 40, TINGGI - 40))
gw, gh = gambar.size
ox, oy = (LEBAR - gw) // 2, (TINGGI - gh) // 2
piksel = gambar.load()

target = []
while len(target) < JUMLAH:
    x = random.randrange(gw); y = random.randrange(gh)
    r, g, b = piksel[x, y]
    if r < 28 and g < 28 and b < 28:      # lewati latar hitam
        continue
    target.append((ox + x, oy + y, (r, g, b)))

pygame.init()
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Bucket Lily & Kupu-Kupu")
jam = pygame.time.Clock()
font = pygame.font.SysFont("consolas,couriernew,monospace", 11, bold=True)

GLYPH = {}
def glyph(warna, huruf):
    # bulatkan warna ke 32 tingkat supaya cache huruf tidak meledak
    kunci = (warna[0] // 16, warna[1] // 16, warna[2] // 16, huruf)
    if kunci not in GLYPH:
        c = tuple(min(255, v * 16 + 8) for v in kunci[:3])
        GLYPH[kunci] = font.render(KATA[huruf], True, c)
    return GLYPH[kunci]

def buat_pigmen():
    pigmen = []
    for tx, ty, warna in target:
        # terbentuk dari bawah ke atas, perlahan
        tunda = (1 - ty / TINGGI) * 2.2 + random.uniform(0, 0.9)
        pigmen.append({
            "sx": tx + random.uniform(-320, 320), "sy": ty + random.uniform(260, 620),
            "tx": tx, "ty": ty, "warna": warna, "tunda": tunda,
            "huruf": random.randrange(len(KATA)),
            "goyang": random.uniform(0, math.tau),
        })
    return pigmen

def gambar_kupu(x, y, t):
    kepak = abs(math.sin(t * 14)) * 0.75 + 0.25
    for arah in (-1, 1):
        for (dx, dy, rx, ry, warna) in [
                (32, -17, 36, 23, (255, 150, 200)), (25, 17, 27, 18, (214, 90, 170))]:
            sayap = pygame.Surface((rx * 2, ry * 2), pygame.SRCALPHA)
            pygame.draw.ellipse(sayap, warna + (220,), (0, 0, rx * 2, ry * 2))
            pygame.draw.ellipse(sayap, (255, 230, 245, 210),
                                (rx * 0.5, ry * 0.4, rx * 0.9, ry * 0.9))
            sayap = pygame.transform.scale(sayap, (max(4, int(rx * 2 * kepak)), ry * 2))
            layar.blit(sayap, (x + (dx * kepak if arah > 0 else -dx * kepak - sayap.get_width()),
                               y + dy - ry))
    pygame.draw.ellipse(layar, (60, 35, 55), (x - 4, y - 25, 8, 50))
    pygame.draw.circle(layar, (60, 35, 55), (int(x), int(y - 29)), 7)
    for arah in (-1, 1):
        pygame.draw.line(layar, (60, 35, 55), (x, y - 33), (x + arah * 17, y - 52), 2)

pigmen = buat_pigmen()
jejak = []
mulai = pygame.time.get_ticks() / 1000
jalan = True
while jalan:
    for e in pygame.event.get():
        if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
            jalan = False
        if e.type == pygame.MOUSEBUTTONDOWN or (e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE):
            pigmen = buat_pigmen(); jejak = []
            mulai = pygame.time.get_ticks() / 1000
    t = pygame.time.get_ticks() / 1000 - mulai
    layar.fill((0, 0, 0))
    for p in pigmen:
        k = max(0.0, min(1.0, (t - p["tunda"]) / 2.6))
        if k <= 0:
            continue
        k = 1 - (1 - k) ** 3
        goyang = (1 - k) * 12 * math.sin(t * 2.2 + p["goyang"]) \
                 + k * 1.4 * math.sin(t * 1.1 + p["goyang"])
        x = p["sx"] + (p["tx"] - p["sx"]) * k + goyang
        y = p["sy"] + (p["ty"] - p["sy"]) * k
        layar.blit(glyph(p["warna"], p["huruf"]), (x, y))
    # setelah menyatu, foto aslinya memudar masuk: bunganya ketara jelas
    if t > 5.4:
        alfa = min(255, int((t - 5.4) / 1.6 * 255))
        permukaan = pygame.image.fromstring(gambar.tobytes(), gambar.size, "RGB")
        permukaan.set_alpha(alfa)
        layar.blit(permukaan, (ox, oy))
    # kupu-kupu mengitari
    kx = LEBAR / 2 + math.cos(t * 0.8) * 290
    ky = 410 + math.sin(t * 1.6) * 230 + math.sin(t * 3.0) * 26
    jejak.append((kx, ky))
    if len(jejak) > 46:
        jejak.pop(0)
    for i, (jx, jy) in enumerate(jejak):
        if i % 3 == 0:
            kilau = pygame.Surface((10, 10), pygame.SRCALPHA)
            pygame.draw.circle(kilau, (255, 215, 150, int(i / len(jejak) * 200)), (5, 5), 3)
            layar.blit(kilau, (jx - 5, jy - 5))
    gambar_kupu(kx, ky, t)
    pygame.display.flip()
    jam.tick(60)
pygame.quit()
