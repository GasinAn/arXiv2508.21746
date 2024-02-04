import numpy as np
from pesummary.io import read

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

    data = read(f"data/eta/IGWN-GWTC3p0-v2-{event}_PEDataRelease_mixed_cosmo.h5")
    samples_dict = data.samples_dict
    posterior_samples = samples_dict["C01:SEOBNRv4PHM"]
    eta = posterior_samples["symmetric_mass_ratio"]

    dphi2 = np.random.choice(dphi2, 1000000)
    eta = np.random.choice(eta, 1000000)
    phi2 = (20/9) * ((743/366) + (11/4)*eta)
    tilde_Omega = (3 * phi2 * dphi2) / (128 * np.pi * eta)

    np.savetxt(f"data/tilde_Omega/{event}_tilde_Omega.txt", tilde_Omega)
