# TODO: Add docstring and explanatory comments
from final_project.py import City

# Nightly rate range for each area
area_rates={
    0: (100,200),
    1: (50,250),
    2: (250, 350),
    3: (150,450),
}

city = City (size =10, area_rates=area_rates)
city.initialize()

# TODO: Seed and 180 iterations
# TODO: Wealth of each host
# TODO: Requested graph (reports/graph1.png)
# TODO: Proposed graph (reports/graph2_v0.png)