# Vermont Challenge: How Do Vermont Rivers Rise and Fall?

Heavy rain can cause Vermont rivers to rise quickly, flooding homes, closing roads, and disrupting daily life. River gauges record these changes and help communities understand what happened during past high-water periods. Your challenge is to build a website or app that helps Vermonters explore how river levels rose and fell during different summers.

The provided CSV dataset contains **960 historical readings** from the Winooski River at Montpelier, Lamoille River at Johnson, Otter Creek at Center Rutland, and White River at West Hartford. For each river in each year from **2023 through 2026**, it includes a 15-day period around the highest river level recorded between June 1 and September 30. Each row shows the highest gauge-height reading in a six-hour interval and the streamflow measured at that same time. Gauge height is the water level in feet above that gauge's reference point; streamflow measures the water passing the gauge in cubic feet per second. These measurements can show when and how quickly a river rose or fell. A summer's highest level does not necessarily mean a flood occurred, and heights at different gauges cannot be compared directly. Instead, compare each reading with that gauge's National Weather Service flood stage, included in every row and listed below. In 2025, every river's highest summer reading came on June 1, the first day of the window, so that year's highest water was probably in May. The readings describe past conditions and are not live flood warnings.

## Columns

| Column | What it holds |
|---|---|
| `station_id` | USGS gauge number, written as text with a `USGS-` prefix (for example `USGS-04286000`), the form USGS web addresses use |
| `river` | River name |
| `community` | Town where the gauge is |
| `summer_year` | Summer the reading belongs to |
| `reading_time_local` | Local time of the reading (EDT) |
| `gage_height_ft` | Water level, in feet above the gauge's reference point (station datum) |
| `streamflow_cfs` | Water passing the gauge, in cubic feet per second |
| `flood_stage_ft` | The National Weather Service flood stage for that gauge, in feet; readings at or above it mean minor flooding or worse |

## Flood stages

The National Weather Service sets these levels for each gauge, in feet on the same scale as `gage_height_ft`.

| Gauge | Action | Flood (minor) | Moderate | Major |
|---|---|---|---|---|
| [Winooski River at Montpelier](https://water.noaa.gov/gauges/MONV1) | 11 | 15 | 16 | 17.5 |
| [Lamoille River at Johnson](https://water.noaa.gov/gauges/JONV1) | 10 | 13 | 14 | 16 |
| [Otter Creek at Center Rutland](https://water.noaa.gov/gauges/CENV1) | 6 | 8 | 10 | 12 |
| [White River at West Hartford](https://water.noaa.gov/gauges/WEHV1) | 16 | 18 | 19 | 21 |

## Sources and references

- [Provided CSV dataset](03_vermont_river_high_water_2023_2026.csv)
- [USGS continuous water data](https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous), the original source
- USGS gauge records: [Montpelier](https://waterdata.usgs.gov/monitoring-location/USGS-04286000/), [Johnson](https://waterdata.usgs.gov/monitoring-location/USGS-04292000/), [Center Rutland](https://waterdata.usgs.gov/monitoring-location/USGS-04282000/), and [West Hartford](https://waterdata.usgs.gov/monitoring-location/USGS-01144000/)
