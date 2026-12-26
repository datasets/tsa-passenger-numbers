Fewer people are flying from American airports. From 1 January to 25 December 2026 security staff screened 882 million passengers, 8.5 million fewer than in the same part of 2025. That is too far behind to catch up in six days, so 2026 is the first year to fall since 2020. This dataset has the number of people screened at US airport checkpoints for every day since January 2019, from the Transportation Security Administration (TSA).

## What stands out

- **The year started well and then turned.** January to April 2026 were level with or above the year before. Every month from May to October was below it, and August was 4% down.
- **It is a small fall.** 2026 is still 6% above 2019, the last year before the pandemic.
- **The busiest day on record is 30 November 2025**, the Sunday after Thanksgiving, with 3.1 million people. In 2026 the same Sunday had 3 million, the only day of the year to pass that mark.
- **Thanksgiving Day itself is among the quietest.** On 26 November 2026 only 1.4 million people flew.
- **The quietest day was 14 April 2020**, with 113,000 people.

## Data

- `data/daily.csv`: one row per day, with the number of people screened and a seven-day average.
- `data/yearly.csv`: totals by year, and the total up to the same date in each year, so the current year can be compared fairly.

## Caveats

- **People screened, not people flying.** Someone who changes planes without leaving the secure area is counted once. Someone who leaves it and comes back is counted twice.
- **US airports only**, and only passengers who start or re-enter there. People arriving from abroad are not counted unless they catch another flight.
- **The latest year is not finished.** Compare it with the "same date" column, not with full years.
- **Holidays move.** A single day or week can differ from last year's because Thanksgiving or Easter fell on another date.
- **The TSA sometimes revises recent days.**

## Source and licence

Transportation Security Administration, [TSA checkpoint travel numbers](https://www.tsa.gov/travel/passenger-volumes), retrieved 26 December 2026. A work of the US government, so [in the public domain in the United States](https://www.usa.gov/government-copyright). The averages and totals are ours.

## Upkeep

Updated daily, Monday to Friday: a job fetches the TSA's page and checks it before publishing. Figures quoted here and in the chart text are as of 25 December 2026.
