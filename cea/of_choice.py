from rocketcea.cea_obj_w_units import CEA_Obj
import custom_fuels

Chamber_Pressure = 20.0 # in bar
Pressure_Sea_Level = 1.01325 # in bar
OF_Candidates = [1.15, 1.20, 1.25, 1.30, 1.35, 1.40]

Peak_Specific_Impulse = 240.1 # eTOh75 peak sea level impulse obtained from of_sweep.py (O/F 1.35)
Peak_Chamber_Temperature = 3080 # Chamber temp in kelvin at peak isp of 240.1

cea = CEA_Obj(oxName = 'LOX', fuelName = 'EtOH75',
              pressure_units = 'bar', temperature_units = 'K',
              cstar_units = 'm/s', isp_units = 'sec')

print(' O/F   eps   Isp_SL  Isp_vac    Tc     c*   gamma   Isp loss  Tc saved  fuel share')
for of in OF_Candidates:
    Expansion_Ratio = cea.get_eps_at_PcOvPe(Pc=Chamber_Pressure, MR=of, PcOvPe=Chamber_Pressure/Pressure_Sea_Level)
    Sea_level_Specific_Impulse = cea.estimate_Ambient_Isp(Pc=Chamber_Pressure, MR=of, eps=Expansion_Ratio, Pamb=Pressure_Sea_Level)[0]
    Vacuum_Specific_Impulse = cea.get_Isp(Pc=Chamber_Pressure, MR=of, eps=Expansion_Ratio)
    Chamber_Temperature = cea.get_Tcomb(Pc=Chamber_Pressure, MR=of)
    Characteristic_Velocity = cea.get_Cstar(Pc=Chamber_Pressure, MR=of)
    Gamma = cea.get_Chamber_MolWt_gamma(Pc=Chamber_Pressure, MR=of, eps=Expansion_Ratio)[1]
    Specific_Impulse_loss = (Peak_Specific_Impulse - Sea_level_Specific_Impulse) / Peak_Specific_Impulse * 100
    Chamber_Temperature_Saved = Peak_Chamber_Temperature - Chamber_Temperature
    Fuel_Share = 1 / (1 + of) * 100

    print(f'{of:4.2f}  {Expansion_Ratio:4.2f}  {Sea_level_Specific_Impulse:6.1f}  {Vacuum_Specific_Impulse:6.1f}  {Chamber_Temperature:5.0f}  {Characteristic_Velocity:5.0f}  {Gamma:5.3f}  {Specific_Impulse_loss:6.2f}%  {Chamber_Temperature_Saved:5.0f} K  {Fuel_Share:5.1f}%')