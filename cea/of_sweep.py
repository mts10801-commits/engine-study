import numpy as np
import matplotlib.pyplot as plt
from rocketcea.cea_obj_w_units import CEA_Obj
import custom_fuels   # defines EtOH75 and EtOH95

Chamber_Pressure = 20.0 # in bar
Pressure_Sea_Level = 1.01325 # in bar
Oxidiser_Fuel_Ratio_Values = np.linspace(0.8, 2.2, 29) # O/F from 0.8 to 2.2 in steps of 0.05
Fuels = ['EtOH75', 'EtOH95']

fig, ax = plt.subplots(2,2, figsize = (10,8))

for name in Fuels:
    cea = CEA_Obj(oxName='LOX', fuelName=name,
                  pressure_units='bar', temperature_units='K',
                  cstar_units='m/s', isp_units='sec')

    specific_impulse_sea_level, specific_impulse_vacuum, Combustion_Temperature, Characteristic_Velocity, Gamma = [], [], [], [], []

    for of in Oxidiser_Fuel_Ratio_Values:
        expansion_ratio = cea.get_eps_at_PcOvPe(Pc=Chamber_Pressure, MR=of, PcOvPe=Chamber_Pressure/Pressure_Sea_Level)
        specific_impulse_sea_level.append(cea.estimate_Ambient_Isp(Pc=Chamber_Pressure, MR=of, eps=expansion_ratio, Pamb=Pressure_Sea_Level)[0])
        specific_impulse_vacuum.append(cea.get_Isp(Pc=Chamber_Pressure, MR=of, eps=expansion_ratio))
        Combustion_Temperature.append(cea.get_Tcomb(Pc=Chamber_Pressure, MR=of))
        Characteristic_Velocity.append(cea.get_Cstar(Pc=Chamber_Pressure, MR=of))
        Gamma.append(cea.get_Chamber_MolWt_gamma(Pc=Chamber_Pressure, MR=of, eps=expansion_ratio)[1])

    best = np.argmax(specific_impulse_sea_level)
    print(f'{name}: best sea-level Isp {specific_impulse_sea_level[best]:.1f} s at O/F {Oxidiser_Fuel_Ratio_Values[best]:.2f} '
          f'(vacuum {specific_impulse_vacuum[best]:.1f} s, Tc {Combustion_Temperature[best]:.0f} K)')

    ax[0, 0].plot(Oxidiser_Fuel_Ratio_Values, specific_impulse_sea_level, label=name)
    ax[0, 1].plot(Oxidiser_Fuel_Ratio_Values, Combustion_Temperature, label=name)
    ax[1, 0].plot(Oxidiser_Fuel_Ratio_Values, Characteristic_Velocity, label=name)
    ax[1, 1].plot(Oxidiser_Fuel_Ratio_Values, Gamma, label=name)
    
titles = ['Sea-level Specific Impulse (s)', 'Chamber temperature (K)', 'Characteristic Velocity (m/s)', 'Gamma (chamber)']
for a, t in zip(ax.flat, titles):
    a.set_title(t)
    a.set_xlabel('O/F')
    a.grid(True)
    a.legend()

fig.suptitle('Ethanol/LOX at 20 bar, nozzle optimised for sea level')
fig.tight_layout()
fig.savefig('cea/of_sweep.png', dpi=150)
plt.show()