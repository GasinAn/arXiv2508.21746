from astropy.units import s, yr
import arviz as az
import bilby
import h5py
import matplotlib.pyplot as plt
import numpy as np


def get_previous_result():
    from astropy.constants import c as light_speed
    light_speed = light_speed.to('Mpc/yr').value

    f = h5py.File('GW170817_GWTC-1.hdf5', 'r')
    dset = f['IMRPhenomPv2NRT_lowSpin_posterior']
    d_l = dset['luminosity_distance_Mpc']
    size = d_l.size**2
    sample = ((1 -
               (np.random.choice(d_l, size=size)
                / np.random.normal(loc=42.9, scale=3.2, size=size))**2)
              / np.random.normal(loc=42.9, scale=3.2, size=size)*light_speed)
    hist, bin_edges = np.histogram(sample, bins='auto', density=True)
    hist, bin_edges = np.histogram(
        sample, bins=int(bin_edges.size/8), density=True)
    g, p_g = (bin_edges[:-1]+bin_edges[+1:])/2, hist
    return g, p_g


for spin_prior in ('high', 'low'):
    fname = 'outdir/result/sola_0_result.json'
    dirs = (
        f'./GW170817_IMRPhenomPv2_NRTidal_{spin_prior}_spin_vG/',
        f'./GW170817_IMRPhenomPv2_NRTidal_{spin_prior}_spin_vG_no_phase/',
    )

    def hist_dlnG(fname):
        result = bilby.read_in_result(fname)
        dlnG = (result.posterior['dlnG'].to_numpy()*(1/s)).to(1/yr).value
        print(fname, dlnG.mean())
        plt.hist(dlnG, bins='auto', density=True, histtype='step')
        print(az.hdi(dlnG, hdi_prob=0.9))

    for dir in dirs:
        hist_dlnG(dir+fname)

    plt.title(f'GW170817, "{spin_prior} spin" prior')
    plt.xlabel("$G'/G$ [1/yr]")
    num = 1
    ext = 'png'
    match num:
        case 0:
            plt.legend(("with phase modification",
                        "without phase modification"))
            # plt.show()
            plt.savefig(f'{spin_prior}_spin.{ext}', dpi=800)
        case 1:
            g, p_g = get_previous_result()
            plt.plot(g, p_g)
            plt.legend(("with phase modification",
                        "without phase modification",
                        "previous result"))
            plt.xlim((-0.75e-8, +1.5e-8))
            # plt.show()
            plt.savefig(f'{spin_prior}_spin.1.{ext}', dpi=800)
    plt.clf()
