from typing import Dict, List, Tuple

def api_to_chunks(api_data):

    chunks = []

    for company, data in api_data.items():

        if not data:

            continue        # If API returned no data, skip 

        if isinstance(data, List):
            item = data[0]       # if data is a list, take the fist record

        elif isinstance(data, Dict):
            item = data

        text = (
            f"Company: {item.get('companyName')} | "
            f"Price: {item.get('price')}"              # Apple Inc. | 298.01
        )

        chunks.append(text)

    return chunks


def web_to_chunks(
    companies: List[Tuple[str, str]]
)-> List[str]:
    
    chunks = []

    for name, url in companies:

         text = (
            f"Company: {name} | "
            f"Url: {url}"              # Apple Inc. | https://....
        )
         
         chunks.append(text)

    return chunks



# Company: Apple Inc. | Price: 298.01

#become - [0.12, -0.45, 0.78, 0.21,.....]


    




