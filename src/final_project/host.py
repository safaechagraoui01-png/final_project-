"""Host agent for the Airbnb-style city simulation."""

class Host:
    """A property owner who earns rental income and bids for adjacent places."""

    def __init__(self, host_id, place, city, profits=0):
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
        for owned_place_id in self.assets:
            owned_place = self.city.places[owned_place_id]
            opportunities.update(owned_place.neighbours)

        opportunities.difference_update(self.assets)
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
                    "bid_price": self.profits,
                })
        return bids
