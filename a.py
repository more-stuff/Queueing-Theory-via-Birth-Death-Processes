import numpy as np
import matplotlib.pyplot as plt

def simulate_queue(lam, mu, T, seed=42):
    rng = np.random.default_rng(seed)
    X = np.empty(T, dtype=int); X[0] = 0
    u = rng.random(T - 1)
    for n in range(1, T):
        x = X[n-1]; r = u[n-1]
        if r < lam:          X[n] = x + 1
        elif r < lam+mu and x > 0: X[n] = x - 1
        else:                X[n] = x
    return X

lam, mu, rho = 0.3, 0.5, 0.6
X = simulate_queue(lam, mu, 20_000)

fig, axes = plt.subplots(2, 1, figsize=(12, 7))

axes[0].plot(X, lw=0.4)
axes[0].set(xlabel="n", ylabel="Xn", title=f"a-i) Trajectory  λ={lam}  μ={mu}  ρ={rho}")

states = np.arange(16)
pi_emp = np.array([(X == i).mean() for i in states])
pi_th  = (1 - rho) * rho**states
w = 0.35
axes[1].bar(states - w/2, pi_emp, w, label="Empirical")
axes[1].bar(states + w/2, pi_th,  w, label=r"$(1-\rho)\rho^i$", alpha=0.8)
axes[1].set(xlabel="i", ylabel="π_i", title="a-ii) Stationary distribution")
axes[1].legend()

plt.tight_layout()
plt.savefig("a.png", dpi=150)
plt.show()
