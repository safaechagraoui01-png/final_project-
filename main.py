# TODO: Add docstring and explanatory comments
import random

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from final_project.city import City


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
# One bar per host, sorted from smallest to largest wealth
graph_df = wealth_df.sort_values(by="wealth")
graph_df["rank"] = range(len(graph_df))     # position after sorting
graph_df["wealth_m"] = graph_df["wealth"]/1_000_000 # wealth in millions
area_names = {0: "0: bottom-left", 1: "1: bottom-right", 2: "2: top-left", 3:"3: top-right"}
graph_df["area"] = graph_df["area"].replace(area_names)  # names instead of numbers

# Bar height = wealth, bar colour = area of origin
plt.figure(figsize=(12,5)) # wider figure so 100 bars fit
sns.barplot(data=graph_df, x="rank", y="wealth_m", hue="area",
            hue_order=list(area_names.values())) # legend in order of 0,1,2,3
plt.title("Host wealth after 15 years, by area of origin")
plt.xlabel("Hosts, sorted from least to most wealthy")
plt.ylabel("Wealth (millions)")
plt.xticks([])  # hide the 100 crowded host labels
plt.legend(title="Area of origin")
plt.tight_layout() # keep labels inside the image
plt.savefig("reports/graph1.png")
plt.close() # start the next graph with a clean figure


# TODO: Proposed graph (reports/graph2_v0.png)
