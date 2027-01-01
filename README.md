# MathCelebrity Math Dataset

Statistics, methods and research about the math problems sent to [MathCelebrity](https://www.mathcelebrity.com/) since the site began saving them.

**The problems themselves are not here.** This repository holds totals, charts and methods. The problem records are private.

## The numbers

<!-- numbers -->
**Data as of 2027-01-01T09:00:01Z** · updated every night

| Measure | Value | How it is measured |
|---|---|---|
| Saved records | 92,578,627 | Exact count. The records include automated requests, such as search engines. |
| Added in 7, 30 and 90 days | 448,919 · 1,715,648 · 5,912,997 | Full days, UTC |
| Different problems | 9,958,534 | Exact count. Capital letters and spaces are ignored |
| Repeated records | 89.2% | Records whose problem was already saved |
| Records with a known calculator | 30.9% | 735 calculators. Doubtful old labels left out |
| Records with a known PatternIQ™ pattern | 4.4% | Most searches have saved one only since December 2026 |
| Regression tests passed | 10,199 of 10,199 | [math-verification](https://github.com/mathcelebrity/math-verification/tree/d3d88648d62100a1e62c48fcffe3492017350fee), 2027-01-01. This is a test list, not the stored records |
| Calculator page time, median | 21,404 µs | 137 problems, 2027-01-01. Whole page program, not the mathematics alone |
| Solution steps per problem | not measured | Steps are worked out when a page opens and are not stored with the record. |
| Word problems and symbolic problems | not measured | The classifier has not been checked yet. |
| Difficulty | not measured | No defensible rubric for single problems yet. |
| Independently verified records | not measured | Verification covers a test list, not the stored records. See verification. |

![Line: total saved records, one point for each night](charts/growth.svg)
<!-- /numbers -->

"Not measured" means that we do not have a number we can stand behind. We never put a zero or a guess in its place.

![Bars: all records, and those with a known calculator and pattern](charts/coverage.svg)

![Line: records saved each day for 90 days](charts/daily.svg)

![Bars: records saved each year](charts/years.svg)

![Bars: records by subject](charts/subjects.svg)

![Bars: calculators with the most records](charts/calculators.svg)

![Bars: all records and the number of different problems](charts/different.svg)

## Download

| File | What it holds |
|---|---|
| [aggregate.json](data/latest/aggregate.json) | Every number above, with dates and methods |
| [subjects.csv](data/latest/subjects.csv) · [calculators_top.csv](data/latest/calculators_top.csv) | Records by subject and calculator |
| [daily.csv](data/latest/daily.csv) · [years.csv](data/latest/years.csv) | Records by day and by year |
| [total_records.csv](data/history/total_records.csv) | The total number of records each night, one line per night |

## Related projects

- [math-verification](https://github.com/mathcelebrity/math-verification): our own regression tests and speed measurements. The test and speed numbers above are copied from there.
- [PatternIQ™ specification](https://mathcelebrity.github.io/patterniq/spec/v1.0/): the public standard for naming kinds of math problems.
- [Research plans](research/README.md): eight studies, with their methods written before the results.

## Using and citing

See [DATA-LICENSE.md](DATA-LICENSE.md) for what you may do with these files, and [CITATION.cff](CITATION.cff) for how to cite them. To ask about the private records, use the [contact page](https://www.mathcelebrity.com/contact.php).
