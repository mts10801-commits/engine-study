from rocketcea.cea_obj import add_new_fuel

# Enthalpies of formation, liquids at 298.15 K, in cal/mol (CEA format)
# Ethanol: -66370 cal/mol = -277.7 kJ/mol
# Water:   -68308 cal/mol = -285.8 kJ/mol
card_75 = """
fuel C2H5OH(L)  C 2 H 6 O 1  wt%=75.0
h,cal=-66370.0  t(k)=298.15
fuel H2O(L)  H 2 O 1  wt%=25.0
h,cal=-68308.0  t(k)=298.15
"""
add_new_fuel('EtOH75', card_75)

card_95 = """
fuel C2H5OH(L)  C 2 H 6 O 1  wt%=95.0
h,cal=-66370.0  t(k)=298.15
fuel H2O(L)  H 2 O 1  wt%=5.0
h,cal=-68308.0  t(k)=298.15
"""
add_new_fuel('EtOH95', card_95)

card_100 = """
fuel C2H5OH(L)  C 2 H 6 O 1  wt%=100.0
h,cal=-66370.0  t(k)=298.15
"""
add_new_fuel('EtOH100', card_100)

from rocketcea.cea_obj_w_units import CEA_Obj   

fuels = ['Ethanol', 'EtOH100', 'EtOH95', 'EtOH75']

if __name__ == '__main__':
    from rocketcea.cea_obj_w_units import CEA_Obj
    fuels = ['Ethanol', 'EtOH100', 'EtOH95', 'EtOH75']
    for name in fuels:
        cea = CEA_Obj(
            oxName='LOX', fuelName=name,
            pressure_units='bar', temperature_units='K',
            cstar_units='m/s', isp_units='sec'
        )
        combustion_temp = cea.get_Tcomb(20, 1.3)
        characteristic_velocity = cea.get_Cstar(20, 1.3)
        print(f'{name:8s}  Tc = {combustion_temp:.0f} K   c* = {characteristic_velocity:.0f} m/s')
       