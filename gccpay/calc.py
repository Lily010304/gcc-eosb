from datetime import date
from .rules import RULES

def years_of_service(start: date, end: date) -> float:
    """Whole calendar years plus the leftover days / 365."""
    if end < start:
        raise ValueError("end date is before start date")
    y = end.year - start.year
    def anniv(n):
        try:
            return start.replace(year=start.year + n)
        except ValueError:            # started on 29 Feb
            return start.replace(year=start.year + n, day=28)
    if anniv(y) > end:
        y -= 1
    return y + (end - anniv(y)).days / 365

def _factor(table, years):
    f = table[0][1]
    for threshold, value in table:
        if years >= threshold:
            f = value
    return f

def calculate(country: str, basic_monthly: float, start: date, end: date, reason: str = "terminate") -> dict:
    """reason: 'terminate' (employer ends contract / contract ends) or 'resign'."""
    r = RULES[country.upper()]
    years = years_of_service(start, end)
    steps, days_total, left, prev = [], 0.0, years, 0
    for limit, per_year in r["bands"]:
        span = left if limit is None else min(left, limit - prev)
        if span > 0:
            d = span * per_year
            days_total += d
            steps.append(f"{span:.2f} years x {per_year} days = {d:.2f} days")
            left -= span
        if limit is not None:
            prev = limit
    daily = basic_monthly / r["day_divisor"]
    gross = days_total * daily
    cap = basic_monthly * r["cap_months"]
    steps.append(f"daily wage = {basic_monthly} / {r['day_divisor']} = {daily:.4f}")
    result = {"country": country.upper(), "currency": r["currency"], "years": round(years, 4),
              "days": round(days_total, 4), "gross": gross, "capped": False, "factor": 1.0,
              "eligible": years >= r["min_years"], "steps": steps, "source": r["source"],
              "assumptions": r["assumptions"]}
    if not result["eligible"]:
        steps.append(f"minimum service is {r['min_years']} year(s): nothing due")
        result["amount"] = 0.0
        return result
    if gross > cap:
        gross, result["capped"] = cap, True
        steps.append(f"capped at {r['cap_months']} months of wage = {cap:.2f}")
    factor = _factor(r["resign_scale"], years) if reason == "resign" else 1.0
    if factor != 1.0:
        steps.append(f"resignation after {years:.2f} years pays {factor:.4f} of the amount")
    result["factor"] = factor
    result["amount"] = round(gross * factor, r["decimals"])
    return result
