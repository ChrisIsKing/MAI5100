# Project 3: Medical Supply Logistics for Guyana's Hinterland

**Type:** Applied · **Course topics:** search (A*, UCS), constraint satisfaction, local search, MDPs / reinforcement learning · **Suggested group size:** 3–5

## 1. Summary

Guyana's hinterland covers about two-thirds of the country but has a small, dispersed population. Delivering medicines, vaccines, test kits, and samples there means combining drones, aircraft, boats, and road vehicles under uncertain weather and demand. Groups will explore how AI can plan these deliveries; which part of the problem you focus on and how you model it are up to your group.

## 2. Motivation

Guyana is large and sparsely populated outside the coast. The 2022 census recorded 878,674 people across 214,999 km². The four hinterland regions together cover 145,353 km² (about 68% of the country) but have 112,822 residents, about 13% of the population ([Wikipedia: Guyana, regional table from the 2022 census](https://en.wikipedia.org/wiki/Guyana)):

| Region | Capital | Area (km²) | Population (2022) | People per km² |
|---|---|---:|---:|---:|
| 1 Barima-Waini | Mabaruma | 20,339 | 38,956 | 1.92 |
| 7 Cuyuni-Mazaruni | Bartica | 47,213 | 30,324 | 0.64 |
| 8 Potaro-Siparuni | Mahdia | 20,051 | 13,598 | 0.68 |
| 9 Upper Takutu-Upper Essequibo | Lethem | 57,750 | 29,944 | 0.52 |
| 4 Demerara-Mahaica (for comparison) | Triumph | 2,232 | 347,759 | 155.80 |

Many hinterland villages are reachable only by small aircraft, river boat, or long unpaved roads. Supplying their health posts is slow and expensive, and medicines can run out or expire.

The government is investing heavily in hinterland connectivity and digital health, which makes better logistics both possible and timely:

- **Drone delivery pilot.** In 2025, the IDB's innovation arm (IDB Lab) partnered with 19Labs to pilot drone delivery of medical supplies to remote hinterland communities, "expected to benefit over 20,000 residents served by 15 telemedicine centres". The drones carry medicines and blood samples for lab testing, with routes of over 100 km ([Stabroek News, 9 Feb 2025](https://www.stabroeknews.com/2025/02/09/news/guyana/idb-lab-pursuing-delivery-of-medical-aid-to-hinterland-by-drones/)).
- **Connectivity.** The government reported providing high-speed internet to over 600 hinterland locations at a cost of US$2.1 million a year, used by the Ministry of Health for telemedicine ([Demerara Waves, 20 May 2025](https://demerarawaves.com/2025/05/20/high-speed-internet-access-to-hinterland-communities-costing-us-millions-annually/)).
- **Malaria.** Malaria is concentrated in Regions 1, 7, 8, and 9, where the Ministry distributed insecticide-treated nets in 2024; an AI malaria-slide app was piloted in Region 9 ([Demerara Waves, 20 Mar 2025](https://demerarawaves.com/2025/03/20/guyana-developing-ai-based-app-for-malaria-testing/)). Test kits and antimalarials are exactly the kind of supply that must reach remote posts reliably.

**Evidence that this works elsewhere.** In Rwanda, drones delivered 12,733 blood product orders between 2017 and 2019. Mean delivery time was 49.6 minutes, 79 minutes faster than road delivery, and blood product expirations fell by 67% after 12 months ([Nisingizwe et al., *Lancet Global Health*, 2022](https://doi.org/10.1016/S2214-109X(22)00048-1)).

## 3. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**Framing the problem**
- Which part of the problem matters most: routing a single urgent delivery, planning a week of deliveries, or deciding how to respond as weather and demand change? Can you connect more than one?
- What is the network? Which depots, facilities, and transport modes, and what are realistic speeds, ranges, payloads, and costs? Where do those numbers come from?
- What are the hard constraints (cold chain, payload, airstrip availability, crew hours), and which goals trade off against each other (speed, cost, stock-outs, fairness across regions)?

**Uncertainty**
- What is uncertain: weather, demand, emergencies, vehicle availability? How would you model it, and how much does modelling it actually change the decisions?
- When is it better to wait for good drone weather than to send a slower boat now?

**Making it useful**
- What question would a Ministry of Health planner actually want answered, for example where to place the next drone hub?
- How will you make the model realistic enough to be credible, while keeping it small enough to solve?

*Course topics you might draw on:* search and heuristics, constraint satisfaction and local search, MDPs, reinforcement learning.

## 4. Data and tools

| Resource | Use | Link / notes |
|---|---|---|
| OpenStreetMap Guyana extract | Settlements, roads, airstrips | [Geofabrik Guyana](https://download.geofabrik.de/south-america/guyana.html) (ODbL) |
| healthsites.io | Health facility locations (crowd-sourced) | [healthsites.io](https://healthsites.io/) (ODbL); verify coverage |
| HydroRIVERS (HydroSHEDS) | River network for boat routes | [hydrosheds.org/products/hydrorivers](https://www.hydrosheds.org/products/hydrorivers) |
| Open-Meteo / ERA5 | Historical and forecast rainfall and wind | [open-meteo.com](https://open-meteo.com/en/docs); [ERA5](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) |
| 2022 census by region | Population for demand estimates | Guyana Bureau of Statistics; summarized on [Wikipedia](https://en.wikipedia.org/wiki/Guyana) |
| `networkx`, `osmnx`, OR-Tools, `python-constraint` | Graphs, search, CSP baselines | Open source |
| HW0 Part C | Your own Guyana road-network code and A* implementation | `hw/hw0` in this repository |

## 5. What success could look like

A realistic, documented model of part of the hinterland network, an AI method that clearly beats simple baselines (such as a fixed weekly schedule), and at least one insight a planner would find useful. How you measure this is part of your proposal.

## 6. Ethics

Decisions about which communities receive supplies first raise equity questions: make prioritization rules explicit and discuss them. Engage with the idea that Indigenous communities should have a voice in services designed for them. Do not use patient-level data.

## 7. Key references

1. Nisingizwe, M. P., et al. (2022). Effect of unmanned aerial vehicle (drone) delivery on blood product delivery time and wastage in Rwanda. *Lancet Global Health*, 10(4), e564–e569. https://doi.org/10.1016/S2214-109X(22)00048-1
2. Stabroek News (2025). IDB Lab pursuing delivery of medical aid to hinterland by drones. https://www.stabroeknews.com/2025/02/09/news/guyana/idb-lab-pursuing-delivery-of-medical-aid-to-hinterland-by-drones/
3. Toth, P., & Vigo, D. (Eds.) (2014). *Vehicle Routing: Problems, Methods, and Applications* (2nd ed.). SIAM.
4. Russell & Norvig, *AIMA* (4th ed.), Ch. 3–4 (search), Ch. 6 (CSPs), Ch. 17 (MDPs), Ch. 22 (RL).
