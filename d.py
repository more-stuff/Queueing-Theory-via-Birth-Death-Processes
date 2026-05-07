import numpy as np
import matplotlib.pyplot as plt


def simulate_queue(lam, mu, T, K, seed=42):
    # escala ambos para que lam+mu <= 0.99
    if lam + mu > 0.99:
        scale = 0.99 / (lam + mu)
        lam, mu = lam * scale, mu * scale
    rng = np.random.default_rng(seed)
    X = np.empty(T, dtype=int)
    X[0] = 0
    u = rng.random(T - 1)
    for n in range(1, T):
        x = X[n - 1]
        r = u[n - 1]

        if r < lam:
            # Intento de llegada: solo incrementa si hay sitio
            X[n] = x + 1 if x < K else x
        elif r < lam + mu:
            # Intento de servicio: solo decrementa si no está vacío
            X[n] = x - 1 if x > 0 else x
        else:
            # Nada ocurre
            X[n] = x
    return X


def pi_finite(rho, K):
    i = np.arange(K + 1)
    if abs(rho - 1) < 1e-9:
        return np.ones(K + 1) / (K + 1)
    return (1 - rho) * rho**i / (1 - rho ** (K + 1))


mu, K = 0.2, 10
rhos = [0.3, 0.5, 0.7, 0.9, 1.0, 1.5, 2.0, 3.0]

pi_K_emp = [(simulate_queue(rho * mu, mu, 200_000, K=K) == K).mean() for rho in rhos]
pi_K_th = [pi_finite(rho, K)[K] for rho in rhos]

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(rhos, pi_K_th, "o-", label=r"Theory $\pi_K$")
ax.plot(rhos, pi_K_emp, "s--", label=r"Empirical $\hat{\pi}_K$")

for r, th, emp in zip(rhos, pi_K_th, pi_K_emp):
    ax.annotate(
        f"{th:.3f}",
        (r, th),
        textcoords="offset points",
        xytext=(-18, 6),
        fontsize=7,
        color="C0",
    )
    ax.annotate(
        f"{emp:.3f}",
        (r, emp),
        textcoords="offset points",
        xytext=(4, -12),
        fontsize=7,
        color="C1",
    )

ax.set(
    xlabel=r"Traffic intensity $\rho$",
    ylabel="Blocking probability",
    title=f"d) Blocking probability  K={K}  μ={mu}",
)
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("d.png", dpi=150)
plt.show()
