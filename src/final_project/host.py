"""Host agent for the Airbnb-style city simulation."""

class Host:
    """A property owner who earns rental income and bids for adjacent places."""
    
    def __init__(self, host_id, place, city, profits=0):
        """Start with one place, its area, and the given profits (default 0)."""
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = {place.place_id}

    def update_profits(self):
        """Add this month's rental earnings from every currently owned listing."""
        for place_id in self.assets:
            place = self.city.places[place_id]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """
        Bid for every unowned neighbouring listing that the host can afford.

        The bid format and spread calculation follow the project brief.
        """
        opportunities = set()
        for place_id in self.assets:
            for neighbour_id in self.city.places[place_id].neighbours:
                if neighbour_id not in self.assets:
                    opportunities.add(neighbour_id)
        bids = []

        for place_id in sorted(opportunities):
            place = self.city.places[place_id]
            ask_price = place.price[max(place.price)]
            if self.profits >= ask_price:
                bids.append({
                    "place_id": place_id,
                    "seller_id": place.host_id,
                    "buyer_id": self.host_id,
                    "spread": self.profits - ask_price,
                    # v0 (original rule): the host bids all its profits
                    # "bid_price": self.profits,
                    # v1 (new rule): the host bids halfway between the asking price and its profits
                    "bid_price": ask_price + (self.profits - ask_price)/2
                })
        return bids
