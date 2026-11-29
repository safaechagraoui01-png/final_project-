import random

#creates the Place class which is used to create the place objects used in the simulation
class Place:
    """A listing on the city grid: its location, area, nightly rate, price history and occupancy."""
    #initialises each property with its ID, owner ID and the city it is in
    def __init__(self, place_id, host_id, city):
        """Store the listing's id, its owner's id and the city it belongs to."""
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        """Work out the neighbours and area, draw a nightly rate for the area, and start the price history at 900 times the rate."""
        #calculates the row and column of the place in the city grid based on its ID
        row = self.place_id // self.city.size
        col = self.place_id % self.city.size

        #creates a list of neighbouring place IDs   
        self.neighbours = []

        #checks the 8 possible neighbouring positions 
        for i in [-1, 0, 1]:
            for j in [-1, 0, 1]:

                #skips the property's own position
                if i == 0 and j == 0:
                    continue

                #calculates the row and column of potential neighbours
                new_row = row + i
                new_col = col + j

                # checks that the neighbour is within the city grid
                if (0 <= new_row < self.city.size and
                        0 <= new_col < self.city.size):
                    # converts the neighbours grid position into its ID
                    neighbour_id = new_row * self.city.size + new_col
                    # adds the neighbours ID to the neighbours list
                    self.neighbours.append(neighbour_id)

        # assigns the property to one of the four city areas
        if row < self.city.size / 2:
            if col < self.city.size / 2:
                self.area = 0
            else:
                self.area = 1
        else:
            if col < self.city.size / 2:
                self.area = 2
            else:
                self.area = 3
        # generates a random nightly rental rate within the property's area range
        self.rate = random.randint(
            self.city.area_rates[self.area][0],
            self.city.area_rates[self.area][1]
        )

        # Stores the property's initial price at simulation month 0
        self.price = {0: 900 * self.rate}

    # Updates the number of days the property is occupied each month
    def update_occupancy(self):
        """Draw this month's occupied days: 5-15 if the rate is above the area's average rate, otherwise 10-20."""

        # Creates a list of rental rates for all properties in the same area
        rates = []
        for place in self.city.places:
            if place.area == self.area:
                rates.append(place.rate)

        # Calculates the average rental rate for the area
        if len(rates) > 0:
            average_rate = sum(rates) / len(rates)
        else:
            average_rate = self.rate

        # Properties with above-average rates have lower occupancy
        if self.rate > average_rate:
            self.occupancy = random.randint(5, 15)

        # Properties with average or below-average rates have higher occupancy
        else:
            self.occupancy = random.randint(10, 20)