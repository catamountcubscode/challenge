# Vermont Challenge: How Are Small Schools Changing?

In many Vermont communities, a small public school is an important place for children and families. When enrollment changes, even by a few students, communities may need to rethink classes, activities, transportation, or future plans. Your challenge is to build a website or app that helps Vermonters explore how enrollment at small schools has changed and compare patterns across schools, counties, and grade groups.

The [provided CSV dataset](05_small_school_enrollment_2015_2025.csv) has **1,433 fall enrollment records for 134 Vermont public schools across all 14 counties**. Each selected school averaged **fewer than 200 students** in the 2017–18 and 2018–19 school years. Each row represents one school in one available school year from **2014–15 through 2024–25**. It gives the school's county and counts for kindergarten through grade 5, grades 6–8, and grades 9–12, plus a total of those three groups. The grade groups can help show which ages are driving a change; some schools do not serve every grade group. A school may exceed 200 students in later years because selection used only the two baseline years. A missing school-year row is not zero enrollment or proof of closure. County means the school's location, not where every student lives.

**About this data:** it's based on the Vermont Agency of Education's enrollment data, simplified for the challenge. Preschool isn't included, because preschool reporting changed in 2017–18. The source's 2017–18 counts were reported differently from other years, so each school's 2017–18 numbers are **estimates**: the average of its 2016–17 and 2018–19 counts. A few other grade groups that were missing or far below their usual size for a single year were also filled in with the average of the years around them. Treat this as representative data for exploring patterns, not as official counts.

## Columns

| Column | What it holds |
|---|---|
| `school_year` | Fall of the school year, for example 2014-15 |
| `school_id` | Vermont Agency of Education school ID |
| `school_name` | School name |
| `county` | County where the school is located |
| `elementary_k_5_students` | Kindergarten through grade 5 |
| `middle_6_8_students` | Grades 6–8 |
| `high_9_12_students` | Grades 9–12 |
| `total_k_12_students` | Total of the three grade groups |

## Sources and references

- [Provided CSV dataset](05_small_school_enrollment_2015_2025.csv)
- [Vermont Agency of Education: Vermont Education Dashboard enrollment dataset](https://education.vermont.gov/document/vermont-education-dashboard-dataset-enrollment)
- [Original Vermont enrollment workbook](https://education.vermont.gov/sites/aoe/files/documents/edu-ved-enrollment-dataset-20251125.xlsx)
- [Vermont Agency of Education: School Register and fall enrollment context](https://datacollection.education.vermont.gov/collections/School-Register/)
- [Vermont Center for Geographic Information: school locations](https://services1.arcgis.com/BkFxaEFNwHqX3tAw/ArcGIS/rest/services/FS_VCGI_OPENDATA_Facilities_PTSCHOOL_point_K12_SP_v1/FeatureServer/0)
- [Vermont Center for Geographic Information: county boundaries](https://services1.arcgis.com/BkFxaEFNwHqX3tAw/ArcGIS/rest/services/FS_VCGI_OPENDATA_Boundary_BNDHASH_poly_counties_SP_v1/FeatureServer/0)
