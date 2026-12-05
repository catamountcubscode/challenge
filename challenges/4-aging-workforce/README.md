# Vermont Challenge: How Is Vermont's Workforce Changing as Its Population Ages?

Many Vermont communities are getting older. That can change how many people are available to work and what kinds of services residents need. The pattern may differ from county to county, and a larger number of older residents does not tell the whole story: some people continue working well past age 65. Your challenge is to build a website or app that helps Vermonters explore how the age mix and employment of adults changed across the state's counties.

The provided CSV has **546 rows**: one for each of **13 age bands** in each of Vermont's **14 counties** during the **2010–2014**, **2015–2019**, and **2020–2024** American Community Survey (ACS) five-year periods. Each row gives the estimated number of people in that age band, the estimated number employed (civilian employed people plus people in the Armed Forces), and `percent_of_people_in_age_band_who_are_employed`, calculated as employed people divided by all people in the age band, rounded to one decimal place. The age bands begin at 16 because the source table covers people age 16 and older. These are survey estimates for five-year periods, not annual counts; the CSV omits margins of error, so small differences, especially in small counties or narrow age bands, may reflect sampling uncertainty. Age bands have different widths, so compare counts with that in mind.

## Columns

| Column | What it holds |
|---|---|
| `county_fips` | Federal county code |
| `county` | County name |
| `acs_period` | ACS five-year period: 2010-2014, 2015-2019 or 2020-2024 |
| `age_band` | Age band, from 16-19 to 75+ (bands have different widths) |
| `population_in_age_band` | Estimated people in the age band |
| `employed_people_in_age_band` | Estimated employed people (civilian employed plus Armed Forces) |
| `percent_of_people_in_age_band_who_are_employed` | Employed people divided by all people in the age band, as a percent rounded to one decimal place |

## Sources and references

- [Provided CSV dataset](04_aging_population_employment_2010_2024_acs5.csv)
- [2010–2014 ACS 5-year Detailed Table B23001](https://data.census.gov/table/ACSDT5Y2014.B23001), the original table; [Vermont summary file](https://www2.census.gov/programs-surveys/acs/summary_file/2014/data/5_year_by_state/Vermont_All_Geographies_Not_Tracts_Block_Groups.zip) and [table-to-sequence lookup](https://www2.census.gov/programs-surveys/acs/summary_file/2014/documentation/user_tools/ACS_5yr_Seq_Table_Number_Lookup.txt) used for the 2014-ending estimates
- [2020–2024 ACS 5-year Detailed Table B23001](https://data.census.gov/table/ACSDT5Y2024.B23001), the original table; [Census summary file](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b23001.dat) used for the 2024-ending estimates
- [2015–2019 ACS 5-year Detailed Table B23001](https://data.census.gov/table/ACSDT5Y2019.B23001), the original table; [Vermont summary file](https://www2.census.gov/programs-surveys/acs/summary_file/2019/data/5_year_by_state/Vermont_All_Geographies_Not_Tracts_Block_Groups.zip) and [table-to-sequence lookup](https://www2.census.gov/programs-surveys/acs/summary_file/2019/documentation/user_tools/ACS_5yr_Seq_Table_Number_Lookup.txt) used for the 2019-ending estimates
- [Census guidance on comparing ACS data over time](https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data.html)
