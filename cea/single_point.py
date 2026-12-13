from rocketcea.cea_obj_w_units import CEA_Obj

Pc = 20.0       # chamber pressure, bar
MR = 1.3        # O/F mixture ratio by mass
Pamb = 1.01325  # sea-level ambient pressure, bar

C = CEA_Obj(oxName='LOX', fuelName='Ethanol',
            pressure_units='bar', temperature_units='K',
            cstar_units='m/s', isp_units='sec')

eps = C.get_eps_at_PcOvPe(Pc=Pc, MR=MR, PcOvPe=Pc/Pamb)
Tc = C.get_Tcomb(Pc=Pc, MR=MR)
cstar = C.get_Cstar(Pc=Pc, MR=MR)
Isp_vac = C.get_Isp(Pc=Pc, MR=MR, eps=eps)
Isp_sl, mode = C.estimate_Ambient_Isp(Pc=Pc, MR=MR, eps=eps, Pamb=Pamb)

print(f"Expansion ratio: {eps:.2f}")
print(f"Chamber temperature: {Tc:.0f} K")
print(f"c*: {cstar:.0f} m/s")
print(f"Vacuum Isp: {Isp_vac:.1f} s")
print(f"Sea-level Isp: {Isp_sl:.1f} s ({mode})")