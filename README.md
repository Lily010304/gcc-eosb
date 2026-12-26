# gcc-eosb

End-of-service pay calculator for private-sector staff in Kuwait and the UAE. It shows every step, so HR
can check the number, and writes the statement in English or Arabic.

```bash
python -m gccpay kw --basic 600 --start 2018-01-01 --end 2026-12-31 --reason resign --lang ar
python -m gccpay ae --basic 7000 --start 2019-01-01 --end 2026-01-01
python -m unittest discover -s tests      # 16 tests, no dependencies
```

## How it works
- `rules.py` holds the law as **data**: days of wage per year in each band, the cap, minimum service, the
  Kuwait resignation reduction table. Change a number there and nothing else needs touching.
- `calc.py` counts service exactly (whole calendar years plus leftover days), pays each band, applies the
  cap, then the resignation factor. Every step is kept in `steps` and printed.
- `text.py` turns the result into a plain statement for the employee (English / Arabic).

## What is covered
| | Kuwait | UAE |
|---|---|---|
| Bands | 15 days/yr for 5 yrs, then 30 | 21 days/yr for 5 yrs, then 30 |
| Cap | 18 months of wage | 24 months of wage |
| Minimum | none | 1 year |
| Resignation | 0% under 3 yrs, 50% from 3, 66.7% from 5, 100% from 10 | full |

The rules come from published law-firm and HR guides (listed in `rules.py` with the article numbers).
`assumptions` in each rule marks the values to confirm against the official text before production use.
Bahrain and Oman are not included: their gratuity rules are in transition (Oman moves to a savings scheme in 2027).

Next step if useful: read employees from a payroll export (CSV) and flag settlements that differ from the
calculated amount.
