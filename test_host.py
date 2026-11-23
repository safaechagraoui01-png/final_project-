

import sys
sys.path.insert(0, "src")

from final_project.host import Host


# Create a place for testing
class PlaceTest:
    pass


# Create a city for testing
class CityTest:
    pass


# Create the first property
place0 = PlaceTest()
place0.place_id = 0
place0.host_id = 0
place0.area = 0
place0.rate = 100
place0.occupancy = 15
place0.neighbours = [1, 2]
place0.price = {0: 90000}

# Create the second property
place1 = PlaceTest()
place1.place_id = 1
place1.host_id = 1
place1.area = 0
place1.rate = 120
place1.occupancy = 12
place1.neighbours = [0]
place1.price = {0: 1000}

# Create the third property
place2 = PlaceTest()
place2.place_id = 2
place2.host_id = 2
place2.area = 0
place2.rate = 150
place2.occupancy = 10
place2.neighbours = [0]
place2.price = {0: 2000}


# Create the city
city = CityTest()
city.places = {
    0: place0,
    1: place1,
    2: place2
}


# Create the host
host = Host(0, place0, city)


# TEST 1: Initial assets
print("Test 1: Initial assets")
print(host.assets)

# TEST 2: Monthly profits
host.update_profits()

print("Test 2: Monthly profits")
print(host.profits)

# TEST 3: Bids
bids = host.make_bids()

print("Test 3: Generated bids")
print(bids)

