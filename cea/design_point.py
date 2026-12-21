from rocketcea.cea_obj_w_units import CEA_Obj
import custom_fuels
import csv
 
Chamber_Pressure = 20.0        # bar
OF = 1.25                      # Oxidiser to fuel ratio
Sea_Level_Pressure = 1.01325   # bar

cea = CEA_Obj(oxName = 'LOX', fuelName = 'EtOH75',
              pressure_units = 'bar', temperature_units = 'K',
              cstar_units = 'm/s', isp_units = 'sec',
              specific_heat_units = 'kJ/kg-K')

Expansion_Ratio = cea.get_eps_at_PcOvPe(Pc=Chamber_Pressure, MR=OF, PcOvPe=Chamber_Pressure/Sea_Level_Pressure) 
Chamber_Temperature = cea.get_Tcomb(Pc=Chamber_Pressure, MR=OF  )
Characteristic_Velocity = cea.get_Cstar(Pc=Chamber_Pressure, MR=OF)
Sea_Level_Specific_Impulse = cea.estimate_Ambient_Isp(Pc=Chamber_Pressure, MR=OF, eps=Expansion_Ratio, Pamb=Sea_Level_Pressure)[0]
Vacuum_Specific_Impulse = cea.get_Isp(Pc=Chamber_Pressure, MR=OF, eps=Expansion_Ratio)

MW_c, gamma_c = cea.get_Chamber_MolWt_gamma(Pc=Chamber_Pressure, MR=OF, eps=Expansion_Ratio)
T_chamber, T_throat, T_exit = cea.get_Temperatures(Pc=Chamber_Pressure, MR=OF, eps=Expansion_Ratio)

Cp_t, mu_t, k_t, Pr_t = cea.get_Throat_Transport(Pc=Chamber_Pressure, MR=OF, eps=Expansion_Ratio, frozen=1)
mu_t = mu_t * 1e-4     # millipoise conversion to Pa s

rows = [
    ['quantity', 'value', 'units'],
    ['Oxidiser to fuel ratio', OF, '-'],
    ['Chamber Pressure', Chamber_Pressure, 'bar'],
    ['Expansion Ratio', Expansion_Ratio, '-'],
    ['Chamber Temperature', Chamber_Temperature, 'K'],
    ['Temperature Check', T_chamber, 'K'],
    ['Throat Temperature', T_throat, 'K'],
    ['Characteristic Velocity', Characteristic_Velocity, 'm/s'],
    ['Sea Level Specific Impulse', Sea_Level_Specific_Impulse, 's'],
    ['Vacuum Specific Impulse', Vacuum_Specific_Impulse, 's'],
    ['Chamber Molecular Weight', MW_c, 'g/mol'],
    ['Chamber Gamma', gamma_c, '-'],
    ['Throat Specific Heat Capacity', Cp_t, 'kJ/kg-K'],
    ['Throat Dynamic Viscosity', mu_t, 'Pa-s'],
    ['Throat Prandtl Number', Pr_t, '-']
]

for r in rows:
    print(r)

with open('cea/design_point.csv', 'w', newline='') as f:
    csv.writer(f).writerows(rows)