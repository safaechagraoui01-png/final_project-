"""
City class: the grid of places and hosts, and the monthly property market.
"""
import pandas as pd

from final_project.host import Host
from final_project.place import Place

class City:
    """ The whole simulation: a size x size grid of places, their hosts, and the market"""
    def __init__(self, size, area_rates):
        """
        Store the grid size and each area's nightly rate range, starting at step 0.
        """
        self.size = size
        self.area_rates = area_rates
        self.step = 0 # the simulation starts at iteration zero

    def initialize(self):
        """
        Create one Place per grid cell and one Host owning each place.
        """
        n = self.size
        # One place per grid cell, its first owner has the same id
        places = [Place(place_id=x, host_id=x, city=self) for x in range(n*n)]
        for place in places:
            place.setup()
        self.places = places
        # One host per place, owning that place
        hosts = [Host(host_id=x, place=places[x], city=self) for x in range(n*n)]
        self.hosts = hosts

    def approve_bids(self,bids):
        """Sort the bids highest to lowest and approve each one only if the buyer hasn't bought this month and the place hasn't been sold this month.
        Returns the list of approved transactions."""
        # With no bids, there is nothing to approve
        # (an empty DataFrame has no "spread" column to sort by)
        if len(bids) == 0:
            return []
        # Convert the bids to a DataFrame and sort by spread, highest first
        df = pd.DataFrame(bids)
        df = df.sort_values("spread", ascending=False)

        transactions = []
        used_buyers = set() # a buyer can purchase at most one place
        sold_places = set() # each place can be sold only once per iteration
        # df.index keeps each bid's position in the original list
        for i in df.index:
            bid = bids[i]
            if bid["buyer_id"] not in used_buyers and bid["place_id"] not in sold_places:
                # v0 (original rule, active): the winner pays its own bid, which is all its profits.
                # v1 (proposed rule, used for graph2_v1.png): second-price auction. The winner
                # pays the highest competing bid for this place (or the asking price if nobody
                # else bid), and never more than its own bid. To use it, uncomment the 9 lines below.
                # place = self.places[bid["place_id"]]
                # ask_price = place.price[max(place.price)]
                # other_bids = [b["bid_price"] for b in bids
                #               if b["place_id"] == bid["place_id"] and b["buyer_id"] != bid["buyer_id"]]
                # if len(other_bids) > 0:
                #     second_price = max(other_bids)
                # else:
                #     second_price = ask_price
                # bid["bid_price"] = max(ask_price, min(bid["bid_price"], second_price))
                transactions.append(bid)
                used_buyers.add(bid["buyer_id"])
                sold_places.add(bid["place_id"])
        return transactions

    def execute_transactions(self,transactions):
        """For each approved transaction, the buyer pays the seller, the place changes owner, and the sale price is recorded at the current step."""
        for t in transactions:
            buyer = self.hosts[t["buyer_id"]]
            seller = self.hosts[t["seller_id"]]
            place = self.places[t["place_id"]]
             # Money: the buyer pays and the seller receives the bid price
            buyer.profits = buyer.profits - t["bid_price"]
            seller.profits = seller.profits + t["bid_price"]
            # Ownership: the place moves from the seller to the buyer
            seller.assets.remove(place.place_id)
            buyer.assets.add(place.place_id)

            # New owner, and the sale price recorded at the current step

            place.host_id = buyer.host_id
            place.price[self.step] = t["bid_price"]

    def clear_market(self):
        """Collect every host's bids, approve them, and execute the approved ones.
        Returns the list of transactions."""
        # Collect the bids of every host in one list
        bids = []
        for host in self.hosts:
            bids = bids + host.make_bids()
        # Sort, filter and approve them
        transactions = self.approve_bids(bids)
        # Execute only if something was approved
        if len(transactions) > 0:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        """
        Advance one month: update occupancy and profits, then clear the market.
        Returns the list of transactions made this month.
        """
        # Advance one month
        self.step += 1
        # New occupancy for every place
        for place in self.places:
            place.update_occupancy()
        # New profits for every host
        for host in self.hosts:
            host.update_profits()
        # Run the market for this month and return its transactions
        return self.clear_market()
