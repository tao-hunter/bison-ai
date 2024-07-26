# Project Title

BisonAI

## Table of Content:

- [About The App](#about-the-app)
- [Technologies](#technologies)
- [Setup](#setup)
- [Status](#status)

## About The App

There's a google sheet with an address column. For every row in there, following actions are done.

- Create a Google Maps API and capture satellite images of the address
- Make an OpenAI API call to gpt4o with the image uploaded and a prompt.
- Capture the response, parse it and add it to google sheets in other columns.
- Input 1 column per row, output is save 4-5 columns per row.

## Technologies

`pandas`, `openai`, `json`, `google_map_api`

## Setup

- download or clone the repository
- copy `.env` and address csv file
- run `py -m venv env` to set up virtual environment
- navigate to the `env/Scripts` direction and activate
- run `pip install -r requirements.txt` to install necessary modules
- run `python main.py`

## Status

BisonAI is in process.
