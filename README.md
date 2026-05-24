# pypsa — Poland heat usage exploration

Jupyter notebooks exploring Poland's heat usage using [PyPSA](https://pypsa.org) and the [pypsa-pl-mini](https://github.com/instrat-pl/pypsa-pl-mini) dataset.

## Contents

- `heat_exploration.ipynb` — main notebook: space heating demand profile, CHP capacity and dispatch, and a demand vs. dispatch overlay
- `example1.ipynb` — introductory PyPSA example: two-zone electricity market with transmission

## Setup

**Requirements:** Python 3.11+, pip

1. Clone this repo:
   ```bash
   git clone https://github.com/eecoppock/pypsa.git
   cd pypsa
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Launch Jupyter:
   ```bash
   jupyter lab
   ```

4. Open `heat_exploration.ipynb` and run all cells. The first cell will automatically clone the `pypsa-pl-mini` data repository if it isn't already present.

## Data

Heat data comes from [pypsa-pl-mini](https://github.com/instrat-pl/pypsa-pl-mini), a simplified model of Poland's energy system built by [Instrat](https://instrat.pl/en/). It includes:

- A pre-solved network for 2023 (672 hourly snapshots across 4 representative weeks)
- A space heating demand profile derived from 2012 Polish meteorological data
- CHP (combined heat and power) dispatch across coal, gas, biomass, and biogas technologies

## Notes

- The heating demand profile uses **2012 as the weather year** (historical temperature data), applied to the 2023 energy system
- The four representative weeks are Mar 9–15 (spring), May 14–20 (summer), Aug 20–26 (autumn), and Oct 26–Nov 1 (winter) — the "autumn" week falls in late August, so heating demand is zero
- CHP is the main heat-correlated output in this model; dedicated heat buses appear in the full [pypsa-pl](https://github.com/instrat-pl/pypsa-pl) model
