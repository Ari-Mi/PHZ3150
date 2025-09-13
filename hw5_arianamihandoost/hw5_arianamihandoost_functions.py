def displacement(u_init, t, a):
    """This function calculates the total displacement of a body during a time interval t, when the body has initial speed u_init and a constant acceleration a.
    Input: u_init[m/s], t[s], a[m/s^2]
    Output: s[m]"""
    
    s = ((u_init)*t)+(0.5*a*(t**2))
    
    return s