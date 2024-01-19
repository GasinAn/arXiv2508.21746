import pickle
from matplotlib import pyplot as plt

parameters_needed = ['a_1', 'a_2', 'chirp_mass', 'mass_ratio', 'phase', 'phi_12', 'phi_jl', 'psi', 'theta_jn', 'tilt_1', 'tilt_2']

with open('LIGO.pickle', 'rb') as f:
    ligo = pickle.load(f)
with open('no_vG.pickle', 'rb') as f:
    no_vG = pickle.load(f)
with open('vG.pickle', 'rb') as f:
    vG = pickle.load(f)

fig, axs = plt.subplots(3, len(parameters_needed), figsize=(len(parameters_needed)*2, 3*2), layout='constrained')

for i in range(len(parameters_needed)):
    parameter = parameters_needed[i]
    axs[0][i].hist(ligo[parameter], bins='auto', density=True, histtype='step')
    axs[0][i].set_xlabel(parameter)
for i in range(len(parameters_needed)):
    parameter = parameters_needed[i]
    axs[1][i].hist(no_vG[parameter], bins='auto', density=True, histtype='step')
    axs[1][i].set_xlabel(parameter)
for i in range(len(parameters_needed)):
    parameter = parameters_needed[i]
    axs[2][i].hist(vG[parameter], bins='auto', density=True, histtype='step')
    axs[2][i].set_xlabel(parameter)
axs[0][0].set_ylabel('GWTC-3')
axs[1][0].set_ylabel('no varying G')
axs[2][0].set_ylabel('varying G')

fig.suptitle('GW200129_065458')
fig.savefig('comparison.png')
