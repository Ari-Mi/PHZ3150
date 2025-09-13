import numpy as np
def planet_tour(start_location,destination_location):
    """that takes as input the names of the two bodies (start, destination)the traveler wants to travel between, and outputs the necessary information (total distance, travel time).
    Input: start_location, destination_location
    Output: total distance[AU], travel time"""
    
    planets_and_moons = ['Mercury', 'Venus', 'Earth', 'Moon', 'Ceres', 'Mars', 'Jupiter' , 'Io', 'Europa', 'Saturn', 'Titan', 'Neptune', 'Pluto', 'Charon']
    if (start_location or destination_location) not in planets_and_moons:
        while start_location not in planets_and_moons:
            print("You did not select a valid starting point.")
            print(planets_and_moons)
            start_location = input("Please select a starting point from the above list.")
        while destination_location not in planets_and_moons:
            print("You did not select a valid destination.")
            print(planets_and_moons)
            destination_location = input("Please select a destination from the above list.")
        print("Great! The code will proceed.")

        
    space_distances_date1 = np.genfromtxt( "solar_system_date_1.dat", comments = "#" )
    start_body_i = planets_and_moons.index(start_location)
    destination_body_i = planets_and_moons.index(destination_location)
    distance = space_distances_date1[destination_body_i,start_body_i]
    print("The distance between your start and end points are", distance, "AU.")
    
    avg_time = distance/(.001)
    Earth_Hours = distance/(.001)
    Earth_Years = 0
    
    while Earth_Hours > 8760:
        Earth_Years += 1
        Earth_Hours -= 8760

    Earth_Days = 0
    while Earth_Hours > 24:
        Earth_Days += 1
        Earth_Hours -= 24
    
    Earth_Minutes = np.ceil((Earth_Hours*60) % 60)
    Earth_Hours = np.floor(Earth_Hours)
    print("It'll take", Earth_Years, "Earth years,", Earth_Days, "Earth days,", Earth_Hours, "Earth hours", Earth_Minutes, "Earth minutes from", start_location, "to", destination_location)

    
def planet_tour_update(start_location,destination_location):
    """that takes as input the names of the two bodies (start, destination)the traveler wants to travel between, and outputs the necessary information (total distance, travel time).
    Input: start_location, destination_location
    Output: total distance[AU], travel time, number of stops"""
    
    planets_and_moons = ['Mercury', 'Venus', 'Earth', 'Moon', 'Ceres', 'Mars', 'Jupiter' , 'Io', 'Europa', 'Saturn', 'Titan', 'Neptune', 'Pluto', 'Charon']
    if (start_location or destination_location) not in planets_and_moons:
        while start_location not in planets_and_moons:
            print("You did not select a valid starting point.")
            print(planets_and_moons)
            start_location = input("Please select a starting point from the above list.")
        while destination_location not in planets_and_moons:
            print("You did not select a valid destination.")
            print(planets_and_moons)
            destination_location = input("Please select a destination from the above list.")
        print("Great! The code will proceed.")

        
    space_distances_date1 = np.genfromtxt( "solar_system_date_1.dat", comments = "#" )
    start_body_i = planets_and_moons.index(start_location)
    destination_body_i = planets_and_moons.index(destination_location)
    distance = space_distances_date1[destination_body_i,start_body_i]
    print("The distance between your start and end points are", distance, "AU.")
    
    avg_time = distance/(.001)
    Earth_Hours = distance/(.001)
    Earth_Years = 0
    
    while Earth_Hours > 8760:
        Earth_Years += 1
        Earth_Hours -= 8760

    Earth_Days = 0
    while Earth_Hours > 24:
        Earth_Days += 1
        Earth_Hours -= 24
    
    Earth_Minutes = np.ceil((Earth_Hours*60) % 60)
    Earth_Hours = np.floor(Earth_Hours)
    
    number_of_stops = np.floor(distance/.65)
         
    if number_of_stops>0:
        stop = []
        for i in range(int(number_of_stops)):
            stop.append(str(.65*(i+1)))

        f = open('message_to_stations_2.txt', 'w')
        f.write('My trip starts at ' + start_location + ' and ends at ' + destination_location + '. I will need to encounter stations for refueling at ')
        if number_of_stops>1:
            for i in range(len(stop)-1):
                f.write(stop[i]+' AU, ')
            f.write('and ' + stop[-1] + ' AU.')
        else:
            f.write(stop[0] + ' AU.') 
    else:
        f = open('message_to_stations_2.txt', 'w')
        f.write('My trip starts at ' + start_location + ' and ends at ' + destination_location + '. I will not need to stop for fuel.')
        
    print("It'll take", Earth_Years, "Earth years,", Earth_Days, "Earth days,", Earth_Hours, "Earth hours", Earth_Minutes, "Earth minutes from", start_location, "to", destination_location)
    print("You will have to stop for fuel", number_of_stops, "times.")
    
    

    
    
def planet_tour_update2(start_location,destination_location, file = "message_to_stations_3.txt"):
    """that takes as input the names of the two bodies (start, destination)the traveler wants to travel between, and outputs the necessary information (total distance, travel time).
    Input: start_location, destination_location
    Output: total distance[AU], travel time, ideal day, number of stops"""
    
    planets_and_moons = ['Mercury', 'Venus', 'Earth', 'Moon', 'Ceres', 'Mars', 'Jupiter' , 'Io', 'Europa', 'Saturn', 'Titan', 'Neptune', 'Pluto', 'Charon']
    if (start_location or destination_location) not in planets_and_moons:
        while start_location not in planets_and_moons:
            print("You did not select a valid starting point.")
            print(planets_and_moons)
            start_location = input("Please select a starting point from the above list.")
        while destination_location not in planets_and_moons:
            print("You did not select a valid destination.")
            print(planets_and_moons)
            destination_location = input("Please select a destination from the above list.")
        print("Great! The code will proceed.")

        
    space_distances_date1 = np.genfromtxt( "solar_system_date_1.dat", comments = "#" )
    space_distances_date2 = np.genfromtxt( "solar_system_date_2.dat", comments = "#" )
    space_distances_date3 = np.genfromtxt( "solar_system_date_3.dat", comments = "#" )
    
    start_body_i = planets_and_moons.index(start_location)
    destination_body_i = planets_and_moons.index(destination_location)
    
    ideal_date = space_distances_date1[destination_body_i,start_body_i]
    day = 1
    
    if ((space_distances_date2[destination_body_i,start_body_i]) < ideal_date):
        ideal_date = space_distances_date2[destination_body_i,start_body_i]
        day = 2
    if ((space_distances_date3[destination_body_i,start_body_i]) < ideal_date):
        ideal_date = space_distances_date3[destination_body_i,start_body_i]
        day = 3
        
    distance = ideal_date
    print("The shortest distance between your start and end points are %.4f" %distance, "AU. This shortest distance occurs on day", day, ".")
    
    avg_time = distance/(.001)
    Earth_Hours = distance/(.001)
    Earth_Years = 0
    
    while Earth_Hours > 8760:
        Earth_Years += 1
        Earth_Hours -= 8760

    Earth_Days = 0
    while Earth_Hours > 24:
        Earth_Days += 1
        Earth_Hours -= 24
    
    Earth_Minutes = np.ceil((Earth_Hours*60) % 60)
    Earth_Hours = np.floor(Earth_Hours)
    
    number_of_stops = np.floor(distance/.65)
         
    if number_of_stops>0:
        stop = []
        for i in range(int(number_of_stops)):
            stop.append(str(.65*(i+1)))

        f = open(file, 'w')
        f.write('My trip starts at ' + start_location + ' and ends at ' + destination_location + '. I will need to encounter stations for refueling at ')
        if number_of_stops>1:
            for i in range(len(stop)-1):
                x = float(stop[i])
                f.write('%.4f'%x+' AU, ')
            x2 = float(stop[-1])
            f.write('and ' + '%.4f'%x2 + ' AU.')
        else:
            x3 = float(stop[0])
            f.write('%.4f'%x3 + ' AU.') 
    else:
        f = open(file, 'w')
        f.write('My trip starts at ' + start_location + ' and ends at ' + destination_location + '. I will not need to stop for fuel.')
        
    print("It'll take", Earth_Years, "Earth years,", Earth_Days, "Earth days,", Earth_Hours, "Earth hours", Earth_Minutes, "Earth minutes from", start_location, "to", destination_location)
    print("You will have to stop for fuel", number_of_stops, "times.")
    
    
    
   


    
def grand_tour(start_location,destination_location):
    """that takes as input the names of the two bodies (start, destination)the traveler wants to travel between, and outputs the necessary information (total distance, travel time).
    Input: start_location, destination_location
    Output: total distance[AU], travel time, ideal day, additional stop, extra mileage of extra stop, number of fueling stops"""
    
    planets_and_moons = ['Mercury', 'Venus', 'Earth', 'Moon', 'Ceres', 'Mars', 'Jupiter' , 'Io', 'Europa', 'Saturn', 'Titan', 'Neptune', 'Pluto', 'Charon']
    if (start_location or destination_location) not in planets_and_moons:
        while start_location not in planets_and_moons:
            print("You did not select a valid starting point.")
            print(planets_and_moons)
            start_location = input("Please select a starting point from the above list.")
        while destination_location not in planets_and_moons:
            print("You did not select a valid destination.")
            print(planets_and_moons)
            destination_location = input("Please select a destination from the above list.")
        print("Great! The code will proceed.")
        
    tour = ""
    while tour not in ("Yes", "No", "Y", "N"):
        tour = input("Do you want to do a tour? Yes/No or Y/N")
        
        if (tour == "Yes" or tour == "Y"):
            planets_and_moons = ['Mercury', 'Venus', 'Earth', 'Moon', 'Ceres', 'Mars', 'Jupiter' , 'Io', 'Europa', 'Saturn', 'Titan', 'Neptune', 'Pluto', 'Charon']
            space_distances_date1 = np.genfromtxt( "solar_system_date_1.dat", comments = "#" )
            space_distances_date2 = np.genfromtxt( "solar_system_date_2.dat", comments = "#" )
            space_distances_date3 = np.genfromtxt( "solar_system_date_3.dat", comments = "#" )
            
            start_body_i = planets_and_moons.index(start_location)
            destination_body_i = planets_and_moons.index(destination_location)
            
            distance1 = space_distances_date1[start_body_i,destination_body_i]
            distance2 = space_distances_date2[start_body_i,destination_body_i]
            distance3 = space_distances_date3[start_body_i,destination_body_i]
            
            #OPTION 1 STOP FOR USER
            temp_min1 = space_distances_date1[start_body_i, 0]
            for i in space_distances_date1[start_body_i ,: ]:
                if i == 0:
                    continue
                if i < temp_min1:
                    temp_min1 = i
            list1 = list(space_distances_date1[start_body_i ,: ])
            stop = list1.index(temp_min1) #index location of temp_min in the row
            stop_day_1 = planets_and_moons[stop] #actual planet name of the stop
            total_distance1 = temp_min1+distance1 #distance to final destination + distance to the extra stop
            refuel_stops1 = total_distance1//.65
            print("On day 1, you can stop at ", stop_day_1, ". This will be an extra %.4f"%temp_min1, " AU for a total of %.4f"%total_distance1," AU. You will have a total of ", refuel_stops1, " refueling stops.", sep = "")
            
            
            #OPTION 2 STOP FOR USER
            temp_min2 = space_distances_date2[start_body_i, 0]
            for i in space_distances_date2[start_body_i ,: ]:
                if i == 0:
                    continue
                if i < temp_min2:
                    temp_min2 = i
            list2 = list(space_distances_date2[start_body_i ,: ])
            stop2 = list2.index(temp_min2)
            stop_day_2 = planets_and_moons[stop2]
            total_distance2 = temp_min2+distance2
            refuel_stops2 = total_distance2//.65
            print("\nOn day 2, you can stop at ", stop_day_2, ". This will be an extra %.4f"%temp_min2, " AU for a total of %.4f"%total_distance2," AU. You will have a total of ", refuel_stops2, " refueling stops.", sep = "")
                  
            #OPTION 3 STOP FOR USER
            temp_min3 = space_distances_date3[start_body_i, 0]
            for i in space_distances_date3[start_body_i ,: ]:
                if i == 0:
                    continue
                if i < temp_min3:
                    temp_min3 = i
            list3 = list(space_distances_date3[start_body_i ,: ])
            stop3 = list3.index(temp_min3)
            stop_day_3 = planets_and_moons[stop3]        
            total_distance3 = temp_min3+distance3
            refuel_stops3 = total_distance3//.65
            print("\nOn day 3, you can stop at ", stop_day_3, ". This will be an extra %.4f"%temp_min3, " AU for a total of %.4f"%total_distance3," AU. You will have a total of ", refuel_stops3, " refueling stops.", sep = "") 
                        
            stops_for_date = {}

            if (stop_day_1 != stop_day_2 and stop_day_1 != stop_day_3 and stop_day_2 != stop_day_3):
                stops_for_date[stop_day_1] = "%.4f"%total_distance1
                stops_for_date[stop_day_2] = "%.4f"%total_distance2
                stops_for_date[stop_day_3] = "%.4f"%total_distance3
            elif (stop_day_1 == stop_day_2 and stop_day_1 != stop_day_3 and stop_day_2 != stop_day_3):
                stops_for_date[stop_day_1 + "_1"] = "%.4f"%total_distance1
                stops_for_date[stop_day_2 + "_2"] = "%.4f"%total_distance2
                stops_for_date[stop_day_3] = "%.4f"%total_distance3
            elif (stop_day_2 == stop_day_3 and stop_day_1 != stop_day_3 and stop_day_2 != stop_day_1):
                stops_for_date[stop_day_1] = "%.4f"%total_distance1 
                stops_for_date[stop_day_2 + "_1"] = "%.4f"%total_distance2
                stops_for_date[stop_day_3 + "_2"] = "%.4f"%total_distance3
            elif (stop_day_3 == stop_day_1 and stop_day_1 != stop_day_2 and stop_day_2 != stop_day_3):
                stops_for_date[stop_day_1 + "_1"] = "%.4f"%total_distance1
                stops_for_date[stop_day_2] = "%.4f"%total_distance2
                stops_for_date[stop_day_3 + "_2"] = "%.4f"%total_distance3
            elif(stop_day_1 == stop_day_2 and stop_day_1 == stop_day_3 and stop_day_2 == stop_day_3):
                stops_for_date[stop_day_1 + "_1"] = "%.4f"%total_distance1
                stops_for_date[stop_day_2 + "_2"] = "%.4f"%total_distance2
                stops_for_date[stop_day_3 + "_3"] = "%.4f"%total_distance3

            #If I didn't do these name changes, and, for example, stop_day_2 == stop_day 3, then stop_day_2 and its associated value would be replaced by stop_day_3 since they have the same value and all values in dictionaries must be unique
            
            option = input("What stop would you like to travel to?")
            key_list = list(stops_for_date.keys())
            value_list = list(stops_for_date.values())
            
            if (option.upper()+ "_1" == key_list[0].upper()):
                lowest_val = 50000.0
                lowest_key = ""
                for key,value in stops_for_date.items():
                    if "_" in key:
                        if float(value) < lowest_val:
                            lowest_key = key
                            lowest_val = float(value)
                ideal_day = list(stops_for_date.keys()).index(lowest_key)+1
                print("The ideal date for you to travel is date", ideal_day) 
                
            elif (option.upper()+ "_1" == key_list[1].upper() or option.upper()+ "_2" == key_list[1].upper() and "_" in key_list[1]):
                lowest_val = 50000.0
                lowest_key = ""
                for key,value in stops_for_date.items():
                    if "_" in key:
                        if float(value) < lowest_val:
                            lowest_key = key
                            lowest_val = float(value)
                ideal_day = list(stops_for_date.keys()).index(lowest_key)+1
                print("The ideal date for you to travel is date", ideal_day) 
                
            elif (option.upper()+ "_2" == key_list[2].upper() or option.upper()+ "_3" == key_list[1].upper() and "_" in key_list[2]):
                lowest_val = 50000.0
                lowest_key = ""
                for key,value in stops_for_date.items():
                    if "_" in key:
                        if float(value) < lowest_val:
                            lowest_key = key
                            lowest_val = float(value)
                ideal_day = list(stops_for_date.keys()).index(lowest_key)+1
                print("The ideal date for you to travel is date", ideal_day)
                
            else:
                ideal_day = list(stops_for_date.keys()).index(option.capitalize())+1
                lowest_val = stops_for_date[option.capitalize()]
                
            
            trip_distance = float(lowest_val)
            number_of_stops = trip_distance//0.65
            single_day = 650/24 # = 27.083
            distance_to_refuel = 0.6500

            if number_of_stops > 0:
                f = open('message_to_stations_4.txt', 'w')
                f.write('############ Refueling Information ##############\n')
                f.write('############\n\n')
                f.write('########## Starting trip from ' + start_location + ' to ' + destination_location + ' on date ' + str(ideal_day) + ' #########\n' )
                for i in range(int(number_of_stops)):
                    f.write('######### Will refuel on date ' + str(ideal_day) + ' + ' + '%.2f'%(single_day*(i+1)) + ' days at location ' + '%.4f'%(distance_to_refuel*(i+1)) + ' AU\n\n')
            else:
                print("No refueling stops needed!")


        #Run the original function if they say no to the tour
        elif (tour == "No" or tour == "N"):
            planet_tour_update2(start_location,destination_location, "message_to_stations_4.txt")
        else:
            print("Please enter Yes/No or Y/N")
