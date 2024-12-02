from astropy.units import s, yr
import arviz as az
import bilby
import matplotlib.pyplot as plt

for spin_prior in ('high', 'low'):
    fname = 'outdir/result/sola_0_result.json'
    dirs = (
        f'./GW170817_IMRPhenomPv2_NRTidal_{spin_prior}_spin_vG/',
        f'./GW170817_IMRPhenomPv2_NRTidal_{spin_prior}_spin_vG_no_phase/',
    )

    def hist_dlnG(fname):
        result = bilby.read_in_result(fname)
        dlnG = (result.posterior['dlnG'].to_numpy()*(1/s)).to(1/yr).value
        plt.hist(dlnG, bins='auto', density=True, histtype='step')
        print(az.hdi(dlnG, hdi_prob=0.9))

    for dir in dirs:
        hist_dlnG(dir+fname)

    plt.title(f'GW170817, "{spin_prior} spin" prior')
    plt.xlabel("$G'/G$ [1/yr]")
    plt.legend(("with phase modification", "without phase modification"))
    # plt.show()
    plt.savefig(f'{spin_prior}_spin.png', dpi=800)
    plt.clf()
