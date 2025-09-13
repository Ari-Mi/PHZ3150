def kepler_3rd(period):
    """Takes as input the orbital period of a planet in years and returns the orbital distance of a 
planet to the Sun, using the orbital information of Earth.
    Input: period[years]
    Output: orbital distance[meters]"""
    import math
    P1 = 365.25 #orbital period of earth in days
    a1 = 1 #orbital distance of earth in AU
    P2 = period
    
    a2 = math.sqrt((((a1)**3)*((P2)**2))/((P1)**2))
    
    return a2

def piston(V, P0, V0, T0, gamma):
    """Takes an array of N volumes, initial (P; V; T) values, and γ(aka gamma). The function should then calculate the pressures for the piston volumes in V, using the adiabatic law. Then, the function should calculate the temperatures using the ideal gas law. The function should return an (N, 3) array containing (P; V; T) values.
    Input: Volume[L], Initial pressure[atm], Initial Volume[L], Initial Temperature[K], gamma
    Output: (N, 3) array containing (P; V; T) values"""
    #V is an array
    import numpy as np
    
    c1 = (P0*V0)/T0
    c2 = (P0*V0)**gamma
    
    a = np.array([])
    
    for i in range(len(V)):
        P = P0*(V0/V[i])**gamma
        T = (V[i]*P)/c1
        a = np.append(a, [P, V[i], T])
    a = a.reshape(np.shape(V)[0], 3)
    return a
    