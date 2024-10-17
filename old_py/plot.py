import numpy as np
import matplotlib.pyplot as plt
import bilby

fig, ax = plt.subplots(layout="constrained")

for i in (5, 6, 7, 8):
    result = bilby.result.read_in_result(filename=f"../outdir_-{i}/result/sola_3_result.json")
    posterior = result.posterior
    dlnG = posterior["dlnG"]
    ax.hist(dlnG, bins="auto", density=True, histtype="step", label=f"$p(G')=$Uniform$(-10^{{-{i}}},+10^{{-{i}}})$")

ax.legend()
ax.set_title("GW200129")
fig.savefig("result.png")
