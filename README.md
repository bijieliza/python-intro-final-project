# [Fetch population of user given region]

Program accepts a region via input from user, validates it against valid regions and calls the api to find the countries.

## API

This project uses the [RESTCountries](https://api.restcountries.com/countries/v5) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/bijieliza/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

Accepts a region via input, validates it against valid regions, and prints a message "Invalid region entered." on bad input

## CLI Interactions

- **Look up by name** — enter a name of the region to see details for one specific record
