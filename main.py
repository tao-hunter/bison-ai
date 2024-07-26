from dotenv import load_dotenv
from openai import OpenAI
import pandas as pd
import urllib.parse
import requests
import json
import os

load_dotenv()

GOOGLE_MAP_API_KEY = os.getenv("GOOGLE_MAP_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

SYSTEM_PROMPT_TEMPLATE = """I am assessing commercial properties for purchase and you are going to be my evaluator. I am going to upload satellite imagery of potential properties. You will see different types of properties, some with surrounding properties and/or land as part of the image. There are a few things that make a property a good potential buy.
- Ease of Circulation of trucks around a property
- Property with concrete and wide roads that are surrounding the property are good. It means you will have less issues to deal with. - Is there undeveloped land nearby. One of the big things that Real Estate investors do is lock up one property under contract, then go to neighbor and try to buy lot next to it. Oftentimes you can make 1+1=3 in terms of value. Many examples to share
- How many access points are there into and out of the property
- Being able to get trucks in and out two ways makes a piece of land more valuable. The quality of these access points also matters, stop signs, light width etc.
- proximity to major infrastructure roads matters as well, how close to the freeway etc.

Provide analyze of the given image into a JSON format.
You must only provide JSON of following format.

{
  "access_point_quality": ACCESS_POINT_QUAULITY,
  "circulation": CIRCULATION,
  "proximity": PROXIMITY_TO_MAJOR_INFRASTRUCTURE_ROADS
  "undeveloped": IS_THERE_UNDEVELOPED_LAND_NEARBY
}
"""

client = OpenAI(api_key=OPENAI_API_KEY)


def get_lat_lng(api_key, address):
    base_url = "https://maps.googleapis.com/maps/api/geocode/json"
    params = {"address": address, "key": api_key}

    response = requests.get(base_url, params=params)
    results = response.json().get("results", [])

    if not results:
        return None, None

    location = results[0]["geometry"]["location"]
    return location["lat"], location["lng"]


def generate_static_map_url(
    api_key, latitude, longitude, zoom, size, map_type="satellite"
):
    base_url = "https://maps.googleapis.com/maps/api/staticmap"
    center = f"{latitude},{longitude}"

    params = {
        "center": center,
        "zoom": zoom,
        "size": size,
        "maptype": map_type,
        "key": api_key,
    }

    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    return url


def process_addresses(api_key, csv_file):
    df = pd.read_csv(csv_file)
    urls = []
    print(df)

    df["Access Point Quality"] = ""
    df["Circulation"] = ""
    df["Proximity"] = ""
    df["Undeveloped"] = ""

    for index, row in df.iterrows():
        address = row["Address"]
        print(f"Processing address: {address}")

        latitude, longitude = get_lat_lng(api_key, address)

        if latitude is None or longitude is None:
            print(f"Failed to geocode address: {address}")
            url = "Geocoding Failed"
        else:
            url = generate_static_map_url(
                api_key, latitude, longitude, zoom=15, size="600x400"
            )
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": SYSTEM_PROMPT_TEMPLATE},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": url,
                                },
                            },
                        ],
                    }
                ],
                max_tokens=300,
            )
            json_content = response.choices[0].message.content
            json_content = json_content.replace("```", "").replace("json", "")
            json_object = json.loads(json_content)
            df.loc[index, "Access Point Quality"] = json_object["access_point_quality"]
            df.loc[index, "Circulation"] = json_object["circulation"]
            df.loc[index, "Proximity"] = json_object["proximity"]
            df.loc[index, "Undeveloped"] = json_object["undeveloped"]

    df.to_csv(csv_file, index=False)


# Example usage
if __name__ == "__main__":
    api_key = GOOGLE_MAP_API_KEY
    csv_file = "addresses.csv"  # Input CSV file with a column named 'address'

    process_addresses(api_key, csv_file)
    print("Processing complete. Check the output file for results.")
