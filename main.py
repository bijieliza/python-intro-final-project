import os
import requests
import matplotlib.pyplot as plt

BASE_URL = "https://api.restcountries.com/countries/v5"


def fetch_countries(region):
    """
    Fetch countries from a region.
    Returns raw JSON data or None if an error occurs.
    """
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    url = f"{BASE_URL}/region/{region}"

    try:
        response = requests.get(url, headers=headers, timeout=10)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError:
        print("Error: API returned a bad status code.")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API.")
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.RequestException as e:
        print(f"Unexpected error: {e}")

    return None


def process_countries(data):
    """
    Convert API data into a list of dictionaries.
    """
    countries = []

    if not data:
        return countries

    objects = data.get("data", {}).get("objects", [])

    for country in objects:
        #print(objects)
        countries.append({
            "name":  country.get("names", {}).get("common", "N/A"),
            "capital": country.get("capitals", [{}])[0].get("name", "N/A")
               if country.get("capitals") else "N/A",
            "region": country.get("region"),
            "population": country.get("population"),
            "area": country.get("area")
        })
  
    return countries

def display_countries(countries):
    """
    Display countries in a readable format.
    """

    if not countries:
        print("No countries found.")
        return

    print("\nResults:\n")

    for country in countries:
        print(
            f"Name:{country['name']} |"
                        f"Capital: {country['capital']} | "
                        f"Region: {country['region']} | "
                        f"Population: {country['population'] :,} "
                        
                        
        )



def create_population_chart(countries):
    # Sort by population (largest first)
    sorted_countries = sorted(
        countries,
        key=lambda country: country["population"],
        reverse=True
    )[:10]

    names = [country["name"] for country in sorted_countries]
    populations = [country["population"] for country in sorted_countries]

    plt.figure(figsize=(10, 6))
    plt.bar(names, populations)

    plt.title("Top 10 Asian Countries by Population")
    plt.xlabel("Country")
    plt.ylabel("Population")

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("population_chart.png")
    plt.close()
    print("Chart saved as population_chart.png")
def main():
    print("=== Country Lookup Tool ===")

    region = input(
        "Enter a region (Africa, Americas, Asia, Europe, Oceania): "
    ).strip()

    valid_regions = [
        "africa",
        "americas",
        "asia",
        "europe",
        "oceania"
    ]

    if region.lower() not in valid_regions:
        print("Invalid region entered.")
        return

    data = fetch_countries(region)

    countries = process_countries(data)

    display_countries(countries)
    if region.lower() =='asia':
        create_population_chart(countries)
    else:
        print("no chart is created")
if __name__ == "__main__":
    main()