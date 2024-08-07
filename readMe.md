# BisonAI

## Table of Content:

- [Project Title](#project-title)
  - [Table of Content:](#table-of-content)
  - [About The App](#about-the-app)
  - [Technologies](#technologies)
  - [Setup](#setup)
  - [Usage:](#usage)
  - [Status](#status)

## About The App

There's a google sheet with an address column. For every row in there, following actions are done.

Logic:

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

## Usage:

- For a CSV file:

  ```sh
  python bison.py --csv addresses.csv
  ```

- For a Google Sheets URL:

  ```sh
  python bison.py --gsheets <Google_Sheets_URL>
  ```

- For a single address:
  ```sh
  python bison.py --address "1234 Elm Street, Springfield, IL 62704"
  ```

## Status

BisonAI is in process.


function deploy command 
```
gcloud functions deploy bison_demo --runtime=python312 --region=us-central1 --source=. --entry-point=infer  --trigger-http --set-env-vars GENTRACE_API_KEY=<KEY>,GOOGLE_MAP_API_KEY=<KEY>,OPENAI_API_KEY=<KEY>
```