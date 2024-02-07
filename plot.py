import numpy as np
import matplotlib.pyplot as plt
import bilby

result = bilby.result.read_in_result(filename="outdir/label_result.json")
posterior = result.posterior
mu, sigma = posterior["mu"], posterior["sigma"]

rng = np.random.default_rng()
dlnG2 = rng.normal(mu, sigma, (posterior.shape[0], posterior.shape[0]))
dlnG2 = dlnG2.reshape(dlnG2.size)

fig, ax = plt.subplots(layout="constrained")
result = ax.hist(dlnG2, bins="auto", density=True, histtype="step")
ax.set_xlabel(r"${(G'/G)}^2[$yr${}^{-2}]$")
fig.savefig("result.png")
