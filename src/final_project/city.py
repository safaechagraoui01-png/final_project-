# TODO: Add docsttring and explanatory comments
import pandas as pd

from final_project.host import Host
from final_project.place import Place

class City:
    def __init__(self, size, area_rates):
        self.size = size
        self.area_rates = area_rates
        self.step = 0 # the simulation starts at iteration zero

    def initialize(self):
        n = self.size
        places = [Place(place_id=x, host_id=x, city=self) for x in range (n*n)]
        for place in places:
            place.setup()
        self.places = places
        # One host per place, owning that place
        hosts = [Host(host_id=x, place=places[x], city=self) for x in range(n*n)]
        self.hosts = hosts

    # TODO: approve_bids (Jacob)
    # TODO: execute_transactions (Jacob)
    # TODO: clear_market (Jacob)
    # TODO: iterate (Carlos)
