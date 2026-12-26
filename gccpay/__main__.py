import argparse
from datetime import date
from .calc import calculate
from .text import statement
p = argparse.ArgumentParser(prog="gccpay", description="End-of-service calculator for GCC private-sector staff")
p.add_argument("country", choices=["ae", "kw"])
p.add_argument("--basic", type=float, required=True, help="last monthly basic wage")
p.add_argument("--start", required=True, help="YYYY-MM-DD")
p.add_argument("--end", required=True, help="YYYY-MM-DD")
p.add_argument("--reason", choices=["terminate", "resign"], default="terminate")
p.add_argument("--lang", choices=["en", "ar"], default="en")
a = p.parse_args()
print(statement(calculate(a.country, a.basic, date.fromisoformat(a.start), date.fromisoformat(a.end), a.reason), a.lang))
