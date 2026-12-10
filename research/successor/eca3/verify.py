"""Separately formulated numerical checks; same author/session, not external review."""

import json
import math
import model


def newton(q, area, conductance, emissivity, absorbed):
    # Independent two-equation solve; does not call the model's radiation/roots.
    a=area/2
    t=[310.0,310.0]
    for _ in range(60):
        f=[a*(emissivity*5.670374419e-8*(t[i]**4-3.0**4)-absorbed)
           +conductance*(t[i]-t[1-i])-q[i] for i in range(2)]
        if max(map(abs,f))<1e-10:
            return t,max(map(abs,f))
        j0=4*a*emissivity*5.670374419e-8*t[0]**3+conductance
        j1=4*a*emissivity*5.670374419e-8*t[1]**3+conductance
        determinant=j0*j1-conductance**2
        t=[t[0]-(j1*f[0]+conductance*f[1])/determinant,
           t[1]-(conductance*f[0]+j0*f[1])/determinant]
    raise AssertionError("Independent equilibrium did not converge")


def heun(areas,heats,capacities,k,initial,duration,dt):
    # Direct energy balances; no model RHS, stepping or radiation helper is used.
    def derivative(t):
        p=[q-a*(0.85*5.670374419e-8*(temp**4-3**4)-100)
           for q,a,temp in zip(heats,areas,t)]
        if len(t)==2:
            flow=k*(t[0]-t[1]);p[0]-=flow;p[1]+=flow
        return [v/c for v,c in zip(p,capacities)]
    t=list(initial);elapsed=0
    while elapsed<duration:
        h=min(dt,duration-elapsed)
        u=derivative(t);pred=[a+h*b for a,b in zip(t,u)];v=derivative(pred)
        t=[a+h*(b+c)/2 for a,b,c in zip(t,u,v)];elapsed+=h
    return t


def verify():
    max_temp_error=max_residual=0.0;comparisons=0
    for eps,b in ((0.85,100),(0.75,140),(0.95,60)):
        for k in (0,1,2,5,10):
            for area in (0.6,0.8):
                for q in ((80,80),(160,80),(80,160),(160,160)):
                    e=model.Environment(eps,b)
                    got=model.equilibrium(q,area,k,e)
                    ref,res=newton(q,area,k,eps,b)
                    max_temp_error=max(max_temp_error,*(abs(x-y) for x,y in zip(got,ref)))
                    max_residual=max(max_residual,res);comparisons+=1
    transient=[]
    cases=[((0.0,0.3),(10,80),(2000,2000),0.02,(300,300)),
           ((0.3,0.3),(10,80),(2000,2000),0.02,(306,300)),
           ((0.15,),(90,),(4000,),0,(300,)),
           ((0.6,),(90,),(4000,),0,(327,))]
    for areas,q,c,k,initial in cases:
        sys=model.ThermalSystem(areas,q,c,k)
        r2,_=model.integrate(sys,initial,1200,2)
        r1,_=model.integrate(sys,initial,1200,1)
        h=heun(areas,q,c,k,initial,1200,0.25)
        transient.append({"areas_m2":areas,"rk4_halving_difference_K":max(abs(x-y) for x,y in zip(r2,r1)),
                          "independent_heun_difference_K":max(abs(x-y) for x,y in zip(r1,h))})
    assert max_temp_error<1e-6 and max_residual<1e-7
    assert all(r["independent_heun_difference_K"]<0.02 for r in transient)
    return {"equilibrium_comparisons":comparisons,"maximum_equilibrium_temperature_difference_K":max_temp_error,
            "maximum_independent_balance_residual_W":max_residual,"transients":transient,
            "scope":"algorithmic independence in one session, no external review or physical validation"}


if __name__ == "__main__":
    print(json.dumps(verify(),indent=2,sort_keys=True,allow_nan=False))
