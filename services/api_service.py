# import asyncio
# from typing import Dict, List, Tuple, Any

# import httpx

# API_KEY = "YX82fp16OttIOtMaO08PvxLMi9Pu7aN9"
# BASE_URL = "https://financialmodelingprep.com/stable"

# COMPANIES = [
#     "AAPL",
#     "MSFT",
#     "GOOGL",
#     "AMZN",
#     "TSLA"
# ]

# async def fetch_company_data(
#         company: str
# ) -> Tuple[str, List[Dict[str, Any]]]:
    
#     url = (
#         f"{BASE_URL}/profile"
#         f"?symbol={company}"
#         f"&apikey={API_KEY}"
#     )


# async def fetch_all_companies_data(
# ) -> Tuple[str, List[Dict[str, Any]]]:
    
#    task = [
#        fetch_company_data(company)
#        for company in COMPANIES
#     ]
   
#    result = await asyncio.gather(
#         *task
#     )
   



import asyncio
from typing import Dict, List, Tuple, Any

import httpx

API_KEY = "YX82fp16OttIOtMaO08PvxLMi9Pu7aN9"

BASE_URL = "https://financialmodelingprep.com/stable"

COMPANIES = [
    "AAPL",
    "MSFT",
    "GOOGL",
    "AMZN",
    "TSLA"
]


async def fetch_company_data(
    company: str
) -> Tuple[str, List[Dict[str, Any]]]:

    url = (
        f"{BASE_URL}/profile"
        f"?symbol={company}"
        f"&apikey={API_KEY}"
    )

    async with httpx.AsyncClient() as client:

        response = await client.get(
            url,
            timeout=15
        )

        return company, response.json()


async def fetch_all_companies_data():

    tasks = [
        fetch_company_data(company)
        for company in COMPANIES
    ]

    results = await asyncio.gather(
        *tasks
    )

    return dict(results)