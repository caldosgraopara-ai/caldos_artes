# Uso: python3 pincel.py entrada.jpg saida.png x y w h [seed]
# Recorta a area (x,y,w,h) e aplica mascara em formato de pincelada.
import sys, random, numpy as np, cv2
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
x, y, w, h = map(int, sys.argv[3:7]); seed = int(sys.argv[7]) if len(sys.argv) > 7 else 7
random.seed(seed); np.random.seed(seed)
img = cv2.imread(src)[y:y+h, x:x+w]
S = 1100 / w; img = cv2.resize(img, (1100, int(h*S)), interpolation=cv2.INTER_LANCZOS4)
H, W = img.shape[:2]
m = np.zeros((H, W), np.uint8)
cv2.ellipse(m, (W//2, H//2), (int(W*.40), int(H*.40)), 0, 0, 360, 255, -1)
for i in range(70):
    yy = random.randint(int(H*.08), int(H*.92)); d = abs(yy-H/2)/(H/2)
    half = W*(.47-.25*d*d)*random.uniform(.85, 1.05); cx = W/2+random.uniform(-40, 40)
    x0, x1 = int(cx-half*random.uniform(.9, 1.0)), int(cx+half*random.uniform(.9, 1.0))
    cv2.line(m, (x0, yy+random.randint(-6, 6)), (x1, yy+random.randint(-6, 6)), 255, random.randint(6, 22))
noise = np.random.rand(H, W)
blur = cv2.GaussianBlur(m, (0, 0), 3).astype(float)/255
a = np.clip((blur-noise*.5)*2.2, 0, 1)
a = cv2.GaussianBlur((a*255).astype(np.uint8), (0, 0), 1)
rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); rgba[..., 3] = a
cv2.imwrite(out, rgba)
