import argparse
from dotenv import load_dotenv
import pandas as pd
import os
import requests
import json
import gentrace

from map import get_lat_lng, generate_static_map_url
from llm import evaluate_property
from gspread_pandas import Spread, Client

load_dotenv()

GOOGLE_MAP_API_KEY = os.getenv("GOOGLE_MAP_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_SHEET_CREDENTIALS = os.getenv("GOOGLE_SHEET_CREDENTIALS")

gentrace.init(api_key=os.getenv("GENTRACE_API_KEY"))


def process_addresses(api_key, df):

    urls = []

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
                api_key, latitude, longitude, zoom=17, size="600x400"
            )
            response_json = evaluate_property(url, OPENAI_API_KEY)
            if response_json:
                df.loc[index, "Access Point Quality"] = response_json[
                    "access_point_quality"
                ]
                df.loc[index, "Circulation"] = response_json["circulation"]
                df.loc[index, "Proximity"] = response_json["proximity"]
                df.loc[index, "Undeveloped"] = response_json["undeveloped"]

    return df

def process_single_address(address):
    latitude, longitude = get_lat_lng(GOOGLE_MAP_API_KEY, address)

    if latitude is None or longitude is None:
        print(f"Failed to geocode address: {address}")
        return
    else:
        url = generate_static_map_url(
            GOOGLE_MAP_API_KEY, latitude, longitude, zoom=17, size="600x600"
        )

        response_json = evaluate_property(url, OPENAI_API_KEY)
        if response_json:
            print("LLM Response:")
            print(json.dumps(response_json, indent=2))
            ret = {
                "access_point_quality": response_json["access_point_quality"],
                "circulation": response_json["circulation"],
                "proximity": response_json["proximity"], 
                "undeveloped" : response_json["undeveloped"],
                "image_url" : url,
                "number_of_access_points" : response_json["number_of_access_points"],
            }
            return ret
    
    return {}
    


def other():
    parser = argparse.ArgumentParser(
        description="Process addresses from a CSV file, Google Sheets URL, or a single address."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--csv", help="Input CSV file with a column named 'Address'")
    group.add_argument(
        "--gsheets", help="Google Sheets URL with a column named 'Address'"
    )
    group.add_argument("--address", help="Single address to process")

    args = parser.parse_args()

    if args.csv:
        df = pd.read_csv(args.csv)
        processed_df = process_addresses(GOOGLE_MAP_API_KEY, df)
        processed_df.to_csv(args.csv, index=False)
    elif args.gsheets:
        client = Client(auth=GOOGLE_SHEET_CREDENTIALS)
        spread = Spread(client=client)
        df = spread.sheet_to_df(sheet=args.gsheets)
        processed_df = process_addresses(GOOGLE_MAP_API_KEY, df)
        spread.df_to_sheet(processed_df, replace=True)
    elif args.address:
        process_single_address(GOOGLE_MAP_API_KEY, args.address)

    print("Processing complete. Check the output file for results.")


