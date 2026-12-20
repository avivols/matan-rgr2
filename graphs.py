from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Берём точки чаще возле нуля, где график колеблется быстрее.
t = np.linspace(1, 650, 20_000)
x = np.r_[0, (1 / t)[::-1]]
y = np.r_[0, (np.sin(t) / t)[::-1]]

# Точки, где sin(1/x) по очереди равен 1 и -1.
k = np.arange(1, 9)
x_k = 1 / (np.pi / 2 + k * np.pi)
y_k = (-1.0) ** k * x_k

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y, color="#2457A6", label=r"$y=x\sin(1/x)$")
ax.plot(x, x, "--", color="gray", linewidth=1, label=r"$y=\pm x$")
ax.plot(x, -x, "--", color="gray", linewidth=1)
ax.scatter(x_k, y_k, color="#C65319", zorder=3, label=r"Точки $x_k$")

ax.set(xlabel="$x$", ylabel="$y$", xlim=(0, 0.23), ylim=(-0.23, 0.23))
ax.grid(alpha=0.25)
ax.legend()
fig.tight_layout()

output_dir = Path("figures")
output_dir.mkdir(exist_ok=True)
fig.savefig(output_dir / "c4-curve.png", dpi=300)
plt.show()