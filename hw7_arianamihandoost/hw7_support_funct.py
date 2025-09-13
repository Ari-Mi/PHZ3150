import numpy as np

def circle(x,x0,y0,r):
    """This function takes as input an array x, the coordinates of the center of the circle (x0,y0) and a radius r, and return all y coordinates of the circle with radius r
    Input: Array x, coordinates of center (x0,y0), and radius r
    Output: All the y coordinates for the circle"""
    y = y0 + np.sqrt((r**2) - ((x - x0)**2))
    y2 = y0 - np.sqrt((r**2) - ((x - x0)**2))
    
    return y,y2

def order_array(input_array):
    """This function takes as input an array of numbers and orders them from smaller to larger.
    Input: input_array
    Output: array of numbers in order"""
    for i in range(len(input_array)):
        for j in range(len(input_array)):
            if input_array[i]<input_array[j]:
                input_array[j],input_array[i] = input_array[i],input_array[j]
    return input_array
    