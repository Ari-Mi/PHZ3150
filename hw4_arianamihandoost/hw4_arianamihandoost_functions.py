def acceleration(u1,u2,t1,t2):
    """This function takes the different speeds[m/s] (u1,u2) of a body at times[s] t1 and t2 and calculates the acceleration[m/s^2] of the body.
    Input: u1[m/s], u2[m/s], t1[s], t2[s]
    Output: a[m/s^2]"""
    a = (u2-u1)/(t2-t1)
    return a