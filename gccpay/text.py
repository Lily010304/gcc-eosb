"""Plain-language statement for the employee, in English or Arabic."""
COUNTRY_AR = {"AE": "الإمارات", "KW": "الكويت"}
def statement(res: dict, lang: str = "en") -> str:
    amt = f"{res['amount']:,.{3 if res['currency']=='KWD' else 2}f} {res['currency']}"
    if lang == "ar":
        cur = {"KWD": "دينار كويتي", "AED": "درهم"}[res["currency"]]
        a = f"{res['amount']:,.{3 if res['currency']=='KWD' else 2}f} {cur}"
        if not res["eligible"]:
            return f"لا توجد مكافأة نهاية خدمة مستحقة ({COUNTRY_AR[res['country']]}): مدة الخدمة أقل من الحد الأدنى."
        s = f"مكافأة نهاية الخدمة ({COUNTRY_AR[res['country']]}): {a}\nمدة الخدمة: {res['years']:.2f} سنة، أي {res['days']:.1f} يوم أجر."
        if res["capped"]: s += "\nتم تطبيق الحد الأقصى المسموح به."
        if res["factor"] != 1.0: s += f"\nنسبة الاستحقاق عند الاستقالة: {res['factor']*100:.0f}%."
        return s
    if not res["eligible"]:
        return f"No end-of-service amount due ({res['country']}): service is below the minimum."
    s = f"End-of-service amount ({res['country']}): {amt}\nService {res['years']:.2f} years = {res['days']:.1f} days of wage."
    if res["capped"]: s += "\nThe legal cap applied."
    if res["factor"] != 1.0: s += f"\nResignation entitlement: {res['factor']*100:.0f}% of the amount."
    return s + "\nHow it was worked out:\n- " + "\n- ".join(res["steps"]) + f"\nRule source: {res['source']}"
