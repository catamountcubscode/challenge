# Vermont Challenge: Which Rural Road Crossings Need a Closer Look?

Rural roads help Vermonters reach school, work, stores, and one another. Small bridges and culverts carry roads over streams or let water pass underneath. When these structures age or are damaged, towns may need to inspect, repair, or replace them. With many crossings to maintain and limited resources, it helps to understand what has already been recorded and where more investigation may be useful. **Build a website or app that helps people explore which rural road crossings might deserve a closer look for future infrastructure updates.**

The provided dataset contains **1,350 town-highway bridges and culverts in 110 rural Vermont towns**, inventoried from **2020 through 2026**. Each row gives a structure's town, road, type, inventory date, condition summary, material, and map coordinates. These fields can help people compare recorded conditions across towns and roads or locate crossings on a map. The sample includes only structures rated **Fair, Poor, Critical, Urgent, or Closed**, with at most 15 per town (every bridge in the inventory plus a random sample of culverts), simplified from the full inventory for the challenge. A culvert's condition is its recorded overall rating; a bridge's summary is the lowest of its known component ratings. These dated inventory observations do not establish current safety, confirm a road closure, or provide a complete count of structures needing work.

## Columns

| Column | What it holds |
|---|---|
| `structure_id` | Unique ID in this dataset |
| `structure_type` | Bridge or Culvert |
| `town` | Vermont municipality |
| `road_name` | Road recorded in the inventory |
| `inventory_date` | Date inventoried (YYYY-MM-DD) |
| `condition_summary` | Recorded or derived rating: Fair, Poor, Critical, Urgent or Closed |
| `condition_basis` | How the rating was obtained: the culvert's overall rating, or the lowest-rated bridge component |
| `material` | Recorded main structure material |
| `latitude` | Decimal degrees |
| `longitude` | Decimal degrees |

## Sources and data

- [Provided CSV dataset](02_rural_roads_bridges_culverts_2020_2026.csv)
- [VT Culverts public inventory](https://www.vtculverts.org/maps/2608e0105bf54b75adc2930ba79b15d7)
- [Vermont rural-town list](https://outside.vermont.gov/agency/ACCD/ACCD_Web_Docs/CD/CPR/Funding-and-Incentives/Municipal-Planning-Grant/CPR-MPG-Procurement-Rural-Town-List.pdf)
