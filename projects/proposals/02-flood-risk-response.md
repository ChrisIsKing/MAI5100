# Project 2: Flood Risk Estimation and Response Planning for Coastal Guyana

**Type:** Applied · **Course topics:** Bayesian networks, HMMs, probabilistic inference, search (A*), MDPs · **Suggested group size:** 4–5

## 1. Summary

Flooding is one of the most serious natural hazards facing coastal Guyana. Groups will explore how AI can help **anticipate where flooding is likely** from rainfall, tide, and drainage conditions, and **support response decisions** such as routing people and equipment while conditions change. What you predict, at what scale, and which decisions you support are up to your group.

## 2. Motivation

Guyana's people live on a narrow, low coastal strip. The coastal plain occupies about 5% of the country's area but is home to more than 90% of its population ([Wikipedia: Geography of Guyana](https://en.wikipedia.org/wiki/Geography_of_Guyana)), and much of it lies below sea level at high tide. An 80-mile sea wall protects coastal settlements, "most of which are below sea level at high tide" ([Wikipedia: Sea Wall, Guyana](https://en.wikipedia.org/wiki/Sea_Wall,_Guyana)). Rainwater must be drained by gravity through sluice gates (*kokers*) at low tide, or by pumping. When heavy rain coincides with high tide, water has nowhere to go.

The 2005 "Great Flood" showed how costly this can be ([Wikipedia: 2005 Georgetown flood](https://en.wikipedia.org/wiki/2005_Georgetown_flood), citing ECLAC and NASA sources):

- About **290,000 people (39% of the population)** were affected.
- Economic losses were estimated at **US$465 million, about 59% of GDP**.
- Some coastal areas received **over 100 cm of rain** between 24 December 2004 and 20 January 2005, the most for a comparable period in over a century.
- Floodwaters peaked around 17 January, when **a high tide and heavy rain coincided** and the East Demerara Water Conservancy could no longer hold the water.
- **Kokers were jammed and canals clogged** with silt and garbage, so water could not drain even after the rain eased.
- **34 people died**, including deaths from leptospirosis after the flood.

The causes in that list (rainfall, tide timing, conservancy level, and the state of the drainage system) are exactly the kind of uncertain, interacting factors that a Bayesian network models well. Flooding remains a recurring threat. In June 2021, a month-long flood had affected about **30,000 households**. The Civil Defence Commission activated its National Emergency Operations Centre, and the Chief Hydro-meteorologist reported more than 3 inches of rain in Georgetown within 90 minutes ([Demerara Waves, 16 Jun 2021](https://demerarawaves.com/2021/06/16/regional-international-experts-coming-to-assess-flood-impact-for-assistance/)). Later that year the government announced GY$7.3 billion in cash transfers to flood-hit farmers ([Demerara Waves, 31 Jul 2021](https://demerarawaves.com/2021/07/31/gyd7-3-billion-direct-cash-transfers-to-be-made-to-thousands-of-flood-hit-farmers/)).

## 3. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**Understanding flood risk**
- What causes flooding in Georgetown and along the coast? Which factors are observable, which are hidden, and how do they interact (rain, tide, kokers, pumps, canals, elevation)?
- What exactly would you predict: flood/no flood, depth, timing? For a neighbourhood, a street, or a road segment? How far ahead is useful?
- How will you represent uncertainty, and how will it change as new observations (rain gauges, reports from residents) arrive over time?

**Supporting decisions**
- Who is the user: residents, the Civil Defence Commission, drainage authorities? What decision does each face, and on what timescale?
- How should decisions change as forecasts are updated? What happens if the prediction is wrong in either direction?
- Which response problem is tractable to model well in a semester?

**Data and validation**
- Much of the most useful data (koker logs, pump status) may not be public. What can you estimate from public data, and what must come from documented expert knowledge or news reports?
- How can past events (2005, 2021) be used to check whether your model is believable?

*Course topics you might draw on:* Bayesian networks, temporal models and filtering, search (A*, UCS), MDPs and decision-making under uncertainty.

## 4. Data and tools

| Resource | Use | Link / notes |
|---|---|---|
| CHIRPS daily rainfall (1981–present, ~5 km) | Historical rainfall | [chc.ucsb.edu/data/chirps](https://www.chc.ucsb.edu/data/chirps); Funk et al. 2015, [doi:10.1038/sdata.2015.66](https://doi.org/10.1038/sdata.2015.66) |
| ERA5 reanalysis (hourly) | Rainfall, wind, pressure | [Copernicus Climate Data Store](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) (free account) |
| Open-Meteo API | Easy access to historical and forecast weather | [open-meteo.com](https://open-meteo.com/en/docs) (free, no key) |
| Copernicus DEM GLO-30 | 30 m elevation model | [Copernicus Data Space](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) |
| OpenStreetMap (Guyana extract) | Roads, canals, buildings, shelters | [Geofabrik Guyana](https://download.geofabrik.de/south-america/guyana.html) (ODbL) |
| Global Flood Database | Satellite-mapped historical flood extents | [global-flood-database.cloudtostreet.ai](https://global-flood-database.cloudtostreet.ai/); Tellman et al. 2021, [doi:10.1038/s41586-021-03695-w](https://doi.org/10.1038/s41586-021-03695-w) |
| Google Flood Hub | Context: AI riverine flood forecasting | [sites.research.google/floods](https://sites.research.google/floods/) |
| Tide predictions | Timing of high and low tides | Use published Georgetown tide tables (MARAD or harmonic predictions); document your source |
| `pgmpy` | Bayes nets and inference in Python | [pgmpy.org](https://pgmpy.org/) |
| `osmnx`, `networkx` | Road graph and A* | Open source |


## 5. What success could look like

A model whose predictions are checked against real historical floods, with its uncertainty clearly communicated, connected to at least one response decision where you can show your approach does better than a simple rule. How you measure this is part of your proposal.

## 6. Ethics

A flood model can affect safety decisions. Be clear that this is a research prototype, not an official warning system. Consider equity: low-income and low-lying communities may be both most at risk and least represented in data. Do not publish personal or household-level data.

## 7. Key references

1. Wikipedia contributors. "2005 Georgetown flood." https://en.wikipedia.org/wiki/2005_Georgetown_flood (summarizes ECLAC and NASA assessments; consult the cited primary sources in your report).
2. Tellman, B., et al. (2021). Satellite imaging reveals increased proportion of population exposed to floods. *Nature*, 596. https://doi.org/10.1038/s41586-021-03695-w
3. Funk, C., et al. (2015). The climate hazards infrared precipitation with stations: a new environmental record for monitoring extremes. *Scientific Data*, 2. https://doi.org/10.1038/sdata.2015.66
4. Koller, D., & Friedman, N. (2009). *Probabilistic Graphical Models*. MIT Press.
5. Russell & Norvig, *AIMA* (4th ed.), Ch. 13–14 (Bayes nets, temporal models) and Ch. 3 (search).
