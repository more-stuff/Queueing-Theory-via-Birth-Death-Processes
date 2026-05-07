import numpy as np
import matplotlib.pyplot as plt

def simulate_queue(lam, mu, T, seed=42):
    rng = np.random.default_rng(seed)
    X = np.empty(T, dtype=int); X[0] = 0
    u = rng.random(T - 1)
    for n in range(1, T):
        x = X[n-1]; r = u[n-1]
        if r < lam:                X[n] = x + 1
        elif r < lam+mu and x > 0: X[n] = x - 1
        else:                      X[n] = x
    return X

mu = 0.5
lambdas = [0.25, 0.35, 0.45, 0.48, 0.50, 0.52]
rhos    = [l / mu for l in lambdas]

L_emp = []
for lam in lambdas:
    Xs = np.minimum(simulate_queue(lam, mu, 100_000), 2000)
    L_emp.append(Xs.mean())

rho_th = np.linspace(0.1, 0.98, 300)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(rho_th, rho_th / (1 - rho_th), label=r"$\rho/(1-\rho)$")
ax.scatter(rhos, L_emp, color="red", zorder=5, label="Empirical L̂")
for r, l in zip(rhos, L_emp):
    ax.annotate(f"ρ={r}", (r, l), textcoords="offset points", xytext=(4, 4), fontsize=7)
ax.axvline(1, ls="--", color="gray", lw=0.8)
ax.set(xlabel="ρ", ylabel="L", title="b) Mean queue length vs traffic intensity", ylim=(0, 60))
ax.legend()
plt.tight_layout()
plt.savefig("b.png", dpi=150)
plt.show()
