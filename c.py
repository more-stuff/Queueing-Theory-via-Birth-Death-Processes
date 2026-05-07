import numpy as np
import matplotlib.pyplot as plt

def simulate_queue(lam, mu, T, K, seed=42):
    rng = np.random.default_rng(seed)
    X = np.empty(T, dtype=int); X[0] = 0
    u = rng.random(T - 1)
    for n in range(1, T):
        x = X[n-1]; r = u[n-1]
        if r < lam and x < K:     X[n] = x + 1
        elif r < lam+mu and x > 0: X[n] = x - 1
        else:                      X[n] = x
    return X

def pi_finite(rho, K):
    i = np.arange(K + 1)
    if abs(rho - 1) < 1e-9:
        return np.ones(K + 1) / (K + 1)
    return (1 - rho) * rho**i / (1 - rho**(K + 1))

mu = 0.5
Ks     = [5, 15, 50]
rhos_c = [0.6, 1.5]

fig, axes = plt.subplots(2, 3, figsize=(14, 7))
for ri, rho in enumerate(rhos_c):
    lam = rho * mu
    for ki, K in enumerate(Ks):
        Xs = simulate_queue(lam, mu, 100_000, K=K, seed=ri*10+ki)
        pi_emp = np.array([(Xs == i).mean() for i in range(K + 1)])
        pi_th  = pi_finite(rho, K)
        s, w   = np.arange(K + 1), 0.35
        ax = axes[ri, ki]
        ax.bar(s - w/2, pi_emp, w, label="Empirical")
        ax.bar(s + w/2, pi_th,  w, label="Theory", alpha=0.8)
        ax.set(title=f"ρ={rho}  K={K}", xlabel="i", ylabel="π_i")
        ax.legend(fontsize=7)

plt.suptitle("c) Finite-capacity stationary distributions")
plt.tight_layout()
plt.savefig("c.png", dpi=150)
plt.show()
