#!/usr/bin/env python3
"""
Query the NZ Charities Register OData API for a charity by name.

Usage: python search_charity.py "Charity Name" [--top N]

Prints a JSON array of up to N matching registered charities to stdout.
"""
import json
import re
import sys

import httpx

ODATA_URL = "https://www.odata.charities.govt.nz/GrpOrgLatestReturns"


def search(name: str, top: int = 5) -> list[dict]:
    safe_name = re.sub(r"[()'\"]", "", name).strip()
    params = {
        "$format": "json",
        "$filter": (
            f"substringof('{safe_name}',Name) and RegistrationStatus eq 'Registered'"
        ),
        "$select": (
            "Name,CharityRegistrationNumber,Activities,Beneficiaries,Sectors,"
            "MainActivityName,MainSectorName,MainBeneficiaryName,"
            "CharitySummaryURL,PercentageSpentOverseas,"
            "CharitablePurpose,"
            "TotalGrossIncome,TotalExpenditure,"
            "TotalAssets,TotalEquity,NetSurplusDeficitForTheYear"
        ),
        "$top": str(top),
    }
    r = httpx.get(ODATA_URL, params=params, timeout=15)
    r.raise_for_status()
    return r.json().get("d", [])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python search_charity.py \"Charity Name\" [--top N]", file=sys.stderr)
        sys.exit(1)

    name = sys.argv[1]
    top = 5
    if "--top" in sys.argv:
        idx = sys.argv.index("--top")
        top = int(sys.argv[idx + 1])

    results = search(name, top)
    print(json.dumps(results, indent=2))
