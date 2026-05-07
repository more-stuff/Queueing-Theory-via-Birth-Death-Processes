import numpy as np

def simulate_queue(lam, mu, T, K=None, seed=42):
    rng = np.random.default_rng(seed)
    X = np.empty(T, dtype=int); X[0] = 0
    u = rng.random(T - 1)
    for n in range(1, T):
        x = X[n-1]; r = u[n-1]
        if r < lam and (K is None or x < K): X[n] = x + 1
        elif r < lam+mu and x > 0:           X[n] = x - 1
        else:                                 X[n] = x
    return X

def pi_finite(rho, K):
    i = np.arange(K + 1)
    if abs(rho - 1) < 1e-9:
        return np.ones(K + 1) / (K + 1)
    return (1 - rho) * rho**i / (1 - rho**(K + 1))

# Strategy i: double mu -> rho=0.6 (simulated as lam=0.3, mu=0.5, same rho)
Xs_i   = simulate_queue(0.3, 0.5, 200_000, seed=1)
L_i_th = 0.6 / 0.4

# Strategy ii: single server, K=5, rho=1.2 (lam=0.6, mu=0.5)
Xs_ii    = simulate_queue(0.6, 0.5, 200_000, K=5)
pi_ii    = pi_finite(1.2, 5)
L_ii_th  = (np.arange(6) * pi_ii).sum()

print(f"Strategy i  (2×μ, ρ=0.6):  L̂={Xs_i.mean():.3f}  L_th={L_i_th:.3f}  blocking≈0")
print(f"Strategy ii (K=5,  ρ=1.2): L̂={Xs_ii.mean():.3f}  L_th={L_ii_th:.3f}  π̂_K={(Xs_ii==5).mean():.3f}  π_K={pi_ii[5]:.3f}")
print()
print("Strategy i da menor L y bloqueo nulo a costa de un segundo servidor.")
print(f"Strategy ii bloquea ~{(Xs_ii==5).mean()*100:.0f}% de las llegadas pero no requiere infraestructura extra.")
