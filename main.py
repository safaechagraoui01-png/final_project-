"""
Run the Airbnb-style city simulation for 15 years (180 monthly steps) and save the graphs to the reports/ folder.

Run from the repo's top folder with: python main.py
"""
import random

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from final_project.city import City


random.seed(2026) # Same seed gives same draws, so the results are reproducible. It must come before city.initialize(), because setup() draws the rates.

# Nightly rate range for each area (from the brief)
area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}

# Build the 10x10 city: one place and one host per cell
city = City (size = 10, area_rates = area_rates)
city.initialize()

# 15 years of monthly steps, recording each month the average latest sale price and how many hosts still own at least one place
graph2_rows = []
for i in range(180):
    transactions = city.iterate()
    total = 0
    for place in city.places:
        total = total + place.price[max(place.price)] # max() of dictionary gives its largest key
    owners = len([host for host in city.hosts if len(host.assets) > 0])
    graph2_rows.append({"step": city.step,
                        "avg_price_m": total/len(city.places)/1_000_000, # average price in millions
                         "owners": owners})

# Wealth = current profits + most recent sale price of every place the host owns
rows = []
for host in city.hosts:
    property_value = 0
    for pid in host.assets:
        place = city.places[pid]
        latest_step = max(place.price)  # max() of a dictionary gives its largest key
        property_value = property_value + place.price[latest_step]
    wealth = host.profits + property_value
    rows.append({"host_id": host.host_id, "area": host.area, "wealth": wealth})

wealth_df = pd.DataFrame(rows)
# graph1: One bar per host, sorted from smallest to largest wealth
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


# graph2_v0: two panels, average property price and number of hosts who still own a place
graph2_df = pd.DataFrame(graph2_rows)
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
graph2_df.plot(kind="line",
               x="step",
               y="avg_price_m",
               legend=False,
               ax=axes[0],
               title="Average property price")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Average latest sale price (millions)")
axes[0].set_ylim(0, 6)  # same scale for v0 and v1, so they can be compared
graph2_df.plot(kind="line",
               x="step",
               y="owners",
               legend=False,
               ax=axes[1],
               color="tab:orange",
               title="Hosts who still own a place")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Number of hosts owning at least one place")
axes[1].set_ylim(0, 105)  # 100 hosts in total, with a little room above the line
fig.suptitle("How prices and ownership change over 15 years")
plt.tight_layout()
plt.savefig("reports/graph2_v0.png")
plt.close()
