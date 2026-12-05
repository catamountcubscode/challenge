# Vermont Challenge: How Healthy Is Lake Champlain?

Lake Champlain provides drinking water and places to swim, fish, and boat. Its health also matters to wildlife and communities that depend on the lake. Runoff from farms, roads, and developed areas can carry **phosphorus, nitrogen, and sediment** into the water. Too much phosphorus can fuel harmful cyanobacteria blooms; winter road salt adds **chloride**, which is also increasing in the lake. **Low dissolved oxygen** is another concern because fish and other aquatic life need oxygen to survive. Your challenge is to build a website or app that helps people explore how water quality varies across Lake Champlain and changes over time.

The provided CSV has **990 rows: one for each of 15 monitoring stations in each month from May through October, 2010 through 2020**. Each row gives the station's monthly average water temperature, water clarity, chlorophyll-a, total nitrogen, dissolved oxygen and chloride. Water temperature helps explain seasonal conditions for aquatic life. Water clarity shows how far sunlight reaches into the lake; chlorophyll-a estimates the amount of algae; and total nitrogen measures a nutrient that supports plant and algae growth. These measurements help people compare locations, seasons and years, even when no single reading signals a problem. Phosphorus is an important lake pollutant, but it is **not included in this CSV**.

**About this data:** it's based on Vermont DEC's 2010–2020 monitoring data, simplified for the challenge. Real readings were averaged by station and month. Not every station was sampled for every measurement every month, so the gaps were filled with **estimated values** that follow each station's usual seasonal pattern and the long-term trends in the real data (more algae and chloride over time, less oxygen and clarity). Most total nitrogen and dissolved oxygen values are estimates, along with some water clarity, chlorophyll-a and chloride values. Treat this as representative data for exploring patterns, not as official measurements.

## Columns

| Column | What it holds |
|---|---|
| `station_id` | Lake monitoring site code (Long-Term Monitoring Program) |
| `station_name` | Location within Lake Champlain |
| `year` | Year |
| `month` | Month, 5 (May) through 10 (October) |
| `water_temp_c` | Average water temperature near the surface, in °C |
| `water_clarity_m` | Average Secchi depth, in meters: how deep a disk stays visible (higher means clearer water) |
| `chlorophyll_a_ug_per_l` | Average chlorophyll-a, in micrograms per liter (a measure of algae) |
| `total_nitrogen_mg_per_l` | Average total nitrogen, in milligrams per liter |
| `dissolved_oxygen_mg_per_l` | Average dissolved oxygen, in milligrams per liter |
| `chloride_mg_per_l` | Average chloride, in milligrams per liter (mostly from road salt) |

## Sources and references

- [Provided CSV dataset](01_lake_champlain_water_quality_2010_2020.csv)
- [Vermont DEC: Lake Champlain monitoring data (2010–2020)](https://dec.vermont.gov/sites/dec/files/wsm/lakes/docs/2010-2020%20Champlain%20data.xlsx)
- [Vermont DEC: Restoring Lake Champlain](https://dec.vermont.gov/watershed/restoring/lake-champlain)
- [Lake Champlain Basin Program: Road salts](https://www.lcbp.org/our-goals/clean-water/toxic-substances/road-salts/)
- [USGS: Dissolved oxygen and water](https://www.usgs.gov/water-science-school/science/dissolved-oxygen-and-water/)
- [EPA: Chlorophyll-a as a water quality indicator](https://www.epa.gov/national-aquatic-resource-surveys/indicators-chlorophyll)
