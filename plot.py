import numpy as np
import matplotlib.pyplot as plt
import bilby

result = bilby.result.read_in_result(filename="outdir/label_result.json")
posterior = result.posterior
mu, sigma = posterior["mu"], posterior["sigma"]

rng = np.random.default_rng()
tilde_Omega = rng.normal(mu, sigma, (posterior.shape[0], posterior.shape[0]))
tilde_Omega = tilde_Omega.reshape(tilde_Omega.size)

fig, ax = plt.subplots(layout="constrained")
result = ax.hist(tilde_Omega, bins="auto", density=True, histtype="step")
ax.set_xlabel(r"$\tilde{\Omega}$")
fig.savefig("result.png")
