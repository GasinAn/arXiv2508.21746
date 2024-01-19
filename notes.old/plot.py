import numpy as np
import bilby
import matplotlib.pyplot as plt

result = bilby.result.read_in_result(filename="result/sola_0_result.json")

Omega = result.posterior["Omega"].to_numpy()
M = result.posterior["total_mass"].to_numpy()
eta = result.posterior["symmetric_mass_ratio"].to_numpy()

varphi_2 = (128*eta) / (3*M) * np.pi * Omega

fig, ax = plt.subplots(layout="constrained")
ax.hist(varphi_2, bins="auto", density=True, histtype="step")
ax.set_xlabel(r"$\varphi_2$")
ax.set_title("GW200129_065458")
fig.savefig("varphi_2.png")
