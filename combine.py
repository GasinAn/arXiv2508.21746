import numpy
import pandas
import bilby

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

samples = []
for event in events:
    tilde_Omega = numpy.loadtxt(f"data/tilde_Omega/{event}_tilde_Omega.txt")
    samples.append(pandas.DataFrame({"tilde_Omega": tilde_Omega[:100000]}))

def hyper_prior(dataset, mu, sigma):
    return (
        numpy.exp(-((dataset["tilde_Omega"] - mu) ** 2) / (2 * sigma**2))
        / (2 * numpy.pi * sigma**2) ** 0.5
    )

for sample in samples:
    sample["prior"] = 1 / 2

evidences = numpy.zeros(len(events))

hp_likelihood = bilby.hyper.likelihood.HyperparameterLikelihood(
    posteriors=samples,
    hyper_prior=hyper_prior,
    log_evidences=evidences,
    max_samples=500,
)

hp_priors = dict(mu=bilby.core.prior.Uniform(-1.0, 1.0, 'mu', r'$\mu$'),
                 sigma=bilby.core.prior.Uniform(0.0, 1.0, 'sigma', r'$\sigma$'))

result = bilby.run_sampler(
    likelihood=hp_likelihood,
    priors=hp_priors,
    sampler='dynesty',
    nlive=1000,
    use_ratio=False,
    outdir='outdir',
    label='label',
    npool=10,
    verbose=True,
    clean=True,
    plot=True,
)
