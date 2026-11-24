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

# TODO: Wealth of each host
# TODO: Requested graph (reports/graph1.png)
# TODO: Proposed graph (reports/graph2_v0.png)
