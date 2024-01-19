import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns
import bilby

result = bilby.result.read_in_result(filename="result/sola_0_result.json")

tilde_Omega = result.posterior["tilde_Omega"].to_numpy()
M = result.posterior["total_mass"].to_numpy()
eta = result.posterior["symmetric_mass_ratio"].to_numpy()

varphi_2 = (20/9) * ((743/366) + (11/4)*eta)
varphi_2 = (128 * np.pi * eta * tilde_Omega) / (3 * varphi_2)
varphi_2_LVK = np.loadtxt("posterior_hierarchical_seob_dphi2_gwtc-3.dat")

fig, ax = plt.subplots(layout="constrained")
result = ax.hist(varphi_2, bins="auto", density=True, histtype="step")
result_LVK = ax.hist(varphi_2_LVK, bins="auto", density=True, histtype="step")
ax.set_xlabel(r"$\delta\hat{\varphi}_{2}$")
ax.set_title(r"Comparison of $\delta\hat{\varphi}_{2}$ results")
ax.legend(["This paper", "LIGO, Virgo, KAGRA"])
fig.savefig("comparison.png")
