# final_project-

- Emily Armstrong : emilyyarmstrong
- Safae Chagraoui : safaechagraoui01-png
- Carlos Molina :  Molina137
- Jacob Taylor-Burks : jacobtb-ai

  Data links :
  https://data.insideairbnb.com/australia/vic/melbourne/2026-09-16/data/listings.csv.gz
  https://data.insideairbnb.com/australia/nsw/sydney/2026-09-16/data/listings.csv.gz 

## Setup
1. Create the environment: `conda env create -f environment.yml`
2. Activate it: `conda activate final_project_env`
3. Install the package: `pip install -e .`

## Part 1: market simulation
Run `python main.py` from the project folder. It uses `random.seed(2026)`, runs 180 steps (15 years) and saves:
- `reports/graph1.png`: wealth of each host at the end (profits plus the latest sale price of the places they own), sorted, coloured by area.
- `reports/graph2_v0.png`: average place price and number of hosts owning a place over time, with the original rule.
- `reports/graph2_v1.png`: the same graph with our new rule (see below).

## Part 2: data analysis
Data (Inside Airbnb, 16 September 2026):
- Melbourne: https://data.insideairbnb.com/australia/vic/melbourne/2026-09-16/data/listings.csv.gz
- Sydney: https://data.insideairbnb.com/australia/nsw/sydney/2026-09-16/data/listings.csv.gz

Data setup:
1. Download listings.csv.gz from each link above.
2. Unzip each file (double-click it, or right-click → Extract All on Windows).
3. Save them in the `data/` folder as `sydney_listings.csv` and `melbourne_listings.csv`. The data is not committed to the repo.
4. Run `notebooks/part2.ipynb` (Restart, then Run All). It saves `reports/graph3.png`.

## Changes and reasons: Part 1
**Rule change**
- **Original rule (runs by default):** a host bids all its profits on a neighbouring place, and the winner pays its whole bid. This makes prices spiral: the average price goes from about 216,000 to 5.4 million in 15 years (`graph2_v0.png`).
- **First idea, dropped:** bidding halfway between the asking price and profits. It slowed prices (about 1.2 million) but changed little else, so we looked for a rule with a more interesting effect.
- **New rule (`graph2_v1.png`):** a second-price auction in `approve_bids()` in `city.py`. The winner pays the highest competing bid for that place, or the asking price if nobody else bid, and never more than its own bid. We put it in `approve_bids()` because that is where the market decides who wins and at what price.
- **What it changes:** the average price only reaches about 0.94 million and there are about four times as many sales. But fewer hosts end up owning places (36 instead of 46), with the biggest owning 5 to 7. Cheaper prices come with more concentrated ownership, because winners keep more money and can buy again sooner.
- **To reproduce `graph2_v1.png`:** uncomment the 9 v1 lines in `approve_bids()` in `src/final_project/city.py`, and change the graph2 `savefig` name in `main.py` to `reports/graph2_v1.png`.