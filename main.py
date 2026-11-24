# TODO: Add docstring and explanatory comments
import random
from final_project.py import City

random.seed(2026) # Same seed gives same draws, so the result are reproducible. It must come before city.initialize(), because setup() draws the rates.

# Nightly rate range for each area
area_rates={
    0: (100,200),
    1: (50,250),
    2: (250, 350),
    3: (150,450),
}

city = City (size =10, area_rates=area_rates)
city.initialize()

# 15 years of monthly steps
for i in range (180):
    transactions = city.iterate()

# Wealth = current profits + most recent sale price of every place the host owns
rows = []
for host in city.hosts:
    property_value = 0
    for pid in host.assets: 
        place = city.places[pid]
        latest_step=max(place.price)  #max() of a dictionary gives its largest key
        property_value = property_value + place.price[latest_step]
    wealth = host.profits + property_value
    rows.append({"host_id": host.host_id, "area": host.area, "wealth": wealth})

    wealth_df = pd.DataFrame(rows)
# TODO: Requested graph (reports/graph1.png)
# TODO: Proposed graph (reports/graph2_v0.png)
