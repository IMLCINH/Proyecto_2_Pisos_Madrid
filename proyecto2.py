import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

barrios = ['Salamanca', 'Chamberí', 'Centro', 'Retiro', 'Tetuán', 'Vallecas']
precios = [5200, 4800, 4500, 4300, 3200, 2400]
colores = ['#2E86C1', '#2E86C1', '#2E86C1', '#2E86C1', '#F39C12', '#E74C3C']

frames = []
for pct in np.linspace(0.05, 1, 18):
    fig, ax = plt.subplots(figsize=(9, 5.2))
    vals = [p * pct for p in precios]
    ax.barh(barrios, vals, color=colores, height=0.6)
    ax.set_xlim(0, 5800)
    ax.set_xlabel('Precio medio (€ / m²)')
    ax.set_title('Proyecto 2 - Precio medio de pisos en Madrid por barrio', fontsize=13, weight='bold', pad=14)
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)
    for j, v in enumerate(vals):
        if v > 300:
            ax.text(v + 80, j, f'{int(v)} €', va='center', fontsize=10)
    plt.tight_layout()
    fig.savefig('frame_temp.png', dpi=110)
    plt.close(fig)
    frames.append(Image.open('frame_temp.png').convert('RGB'))

frames[-1].save('grafico2.png')
frames[0].save('grafico2_animado.gif', save_all=True, append_images=frames[1:], duration=110, loop=0)
print("¡Listo!")
