# final_project-

## Group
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
- **First idea, dropped:** bidding halfway between the asking price and profits. It slowed prices (about 1.2 million) but it only changed how much hosts bid, not how the market works, so we looked for a rule that changes how the winner of a bid is chosen and what they pay.
- **New rule (`graph2_v1.png`):** a second-price auction in `approve_bids()` in `city.py`. The winner pays the highest competing bid for that place, or the asking price if nobody else bid, and never more than its own bid. We put it in `approve_bids()` because that is where the market decides who wins and at what price.
- **What it changes:** the average price only reaches about 1.17 million instead of 5.4 million. But fewer hosts end up owning places (34 instead of 46), with the biggest owning 5 properties instead of 4. Cheaper prices come with more concentrated ownership, because winners pay less than their full profits, so they keep money and can afford to buy again sooner.
- **To reproduce `graph2_v1.png`:** uncomment the 9 v1 lines in `approve_bids()` in `src/final_project/city.py`, and change the graph2 `savefig` name in `main.py` to `reports/graph2_v1.png`.

**Design choices**
- Grid numbering: `place_id = row * size + col`, with row 0 at the bottom, so the areas match the brief (0 bottom-left, 1 bottom-right, 2 top-left, 3 top-right).
- `approve_bids()` puts the bids in a DataFrame sorted by spread, highest first, as the brief says, then approves each bid only if the buyer hasn't bought and the place hasn't been sold this month (tracked with two sets). It returns an empty list when there are no bids, because an empty DataFrame has no "spread" column to sort by.
- `random.seed(2026)` is set before `city.initialize()`, because `setup()` draws the nightly rates, so every run gives the same results.
- Host wealth = current profits + the latest sale price of every place the host owns (the price at the largest step key).

**Fixes and other changes**
- `execute_transactions()`: fixed so the seller is paid and the place moves from the seller's assets to the buyer's.
- `main.py`: added the missing imports and removed a wrong import line; the wealth table is now built once after the loop instead of inside it.
- `graph1`: wealth shown in millions, bars sorted, legend in area order 0 to 3, wider figure, so it is readable.
- `graph2`: two panels (average price and number of owners), because the new rule's main effect is on who owns the places, not only on prices.
- Docstrings and comments added to every class and method, and typos fixed.
- `.gitignore`: ignores the data files, `__pycache__`, `.ipynb_checkpoints`, `.vscode` and `.DS_Store`, so only code and results are committed.

## Pull requests
- `part2` → `main`: the Part 2 notebook and graph3. Opened by Emily, reviewed and merged by Carlos.
- `part1` → `main`: the classes, `main.py` and graphs 1 and 2. Opened by Jacob, reviewed and merged by Carlos.

## Changes and reasons: Part 2
**Research Question**
Our research question was based on " Are listings controlled by few hosts?" (compared across cities). We wanted to focus on the concentration of Airbnb property ownership, particularly whether a relatively small number of hosts control a large share of entire-home listings, therefore, our research question is : What share of active entire-home listings in Sydney and Melbourne is held by hosts with many listings, and does this differ between the two cities?

**Data and filters**
Our analysis uses two datasets obtained from Inside Airbnb, an independent project providing publicly available data on Airbnb listings.

Both datasets correspond to the 16 September 2026 release and cover two Australian cities:

- Melbourne, Australia:[Listings dataset](https://data.insideairbnb.com/australia/vic/melbourne/2026-09-16/data/listings.csv.gz)
- Sydney, Australia:[Listings dataset](https://data.insideairbnb.com/australia/nsw/sydney/2026-09-16/data/listings.csv.gz)

Using datasets from the same release date allows us to compare the two cities within the same period.

To ensure that the analysis remains consistent with our research question, we apply the following filters:

1. Property type: We retain only listings classified as "Entire home/apt", excluding private rooms, shared rooms and other accommodation types. This allows us to focus specifically on entire-home Airbnb properties.

2. Listing activity: We restrict the analysis to active listings, excluding properties that do not meet our activity criteria. This ensures that the comparison focuses on listings participating in the Airbnb market.

The resulting datasets are used to examine how entire-home listings are distributed across hosts of different sizes and whether ownership concentration differs between Melbourne and Sydney.

**Host size groups**

Hosts were classified into three groups based on the number of active entire-home Airbnb listings they control in each city:

- 1 listing: hosts managing exactly one active entire-home listing.
- 2 to 9 listings: hosts managing between two and nine active entire-home listings.
- 10+ listings: hosts managing ten or more active entire-home listings.

These categories allow us to compare the share of listings controlled by individual hosts, smaller multi-listing hosts, and larger hosts. We use the same classification for Melbourne and Sydney to make the comparison consistent.