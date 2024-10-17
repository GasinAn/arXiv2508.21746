import numpy as np
import matplotlib.pyplot as plt
from pesummary.io import read
from astropy.constants import G, c

factor = (G / c**3).to("yr/M_sun").value
c = c.to("Mpc/yr").value
events = ("GW191129_134029",
          "GW200115_042309",
          "GW200225_060421",
          "GW191204_171526",
          "GW200129_065458",
          "GW200311_115853",
          "GW191216_213338",
          "GW200202_154313",
          "GW200316_215756",
)

for event in events:
    dphi2 = np.loadtxt(f"data/dphi2/par_{event}_seob_dphi2.dat")
    dphi2 = np.random.choice(dphi2, 10000000)

    data = read(f"data/eta/IGWN-GWTC3p0-v2-{event}_PEDataRelease_mixed_cosmo.h5")
    samples_dict = data.samples_dict
    posterior_samples = samples_dict["C01:SEOBNRv4PHM"].to_pandas()
    posterior_samples = posterior_samples[["symmetric_mass_ratio", "total_mass", "luminosity_distance"]]
    posterior_samples = posterior_samples.sample(10000000, replace=True)
    eta, M, D_L = posterior_samples["symmetric_mass_ratio"].to_numpy(), posterior_samples["total_mass"].to_numpy(), posterior_samples["luminosity_distance"].to_numpy()

    phi2 = (20/9) * ((743/366) + (11/4)*eta)
    dlnG2 = (3 * phi2 * dphi2) / (104 * eta * (M*factor) * (D_L/c))

    np.savetxt(f"data/dlnG2/{event}_dlnG2.txt", dlnG2)

    fig, ax = plt.subplots(layout="constrained")
    result = ax.hist(dlnG2, bins="auto", density=True, histtype="step")
    ax.set_xlabel(r"${(G'/G)}^2[$yr${}^{-2}]$")
    fig.savefig(f"data/dlnG2/{event}_result.png")
