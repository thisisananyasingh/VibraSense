
import requests
import pandas as pd

# USGS Earthquake API
url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# Search conditions
params = {
    "format": "geojson",

    # Approximate India region
    "minlatitude": 6,
    "maxlatitude": 38,
    "minlongitude": 68,
    "maxlongitude": 98,

    # Minimum earthquake magnitude
    "minmagnitude": 2.5,

    # Date range
    "starttime": "2026-11-08",
    "endtime": "2026-12-08",

    # Most recent earthquakes first
    "orderby": "time",

    # Maximum records per request
    "limit": 20000
}

print("Fetching earthquake data...")

# Send request to API
response = requests.get(
    url,
    params=params,
    timeout=30
)

response.raise_for_status()

# Convert response into Python dictionary
data = response.json()

# Extract earthquake records
earthquakes = pd.json_normalize(data["features"])

# Select required columns
earthquakes = earthquakes[
    [
        "properties.mag",
        "properties.place",
        "properties.time",
        "geometry.coordinates"
    ]
].copy()

# Rename columns
earthquakes.columns = [
    "Magnitude",
    "Location",
    "Time",
    "Coordinates"
]

# Convert Unix timestamp into readable date and time
earthquakes["Time"] = pd.to_datetime(
    earthquakes["Time"],
    unit="ms",
    utc=True
)

# Separate longitude, latitude and depth
earthquakes[
    ["Longitude", "Latitude", "Depth_km"]
] = pd.DataFrame(
    earthquakes["Coordinates"].tolist(),
    index=earthquakes.index
)

# Remove the original coordinates column
earthquakes.drop(
    columns=["Coordinates"],
    inplace=True
)

# Arrange columns
earthquakes = earthquakes[
    [
        "Magnitude",
        "Location",
        "Time",
        "Latitude",
        "Longitude",
        "Depth_km"
    ]
]

# Save data to CSV
earthquakes.to_csv(
    "india_earthquakes.csv",
    index=False
)

# Display results
print("\nEarthquake data for India:\n")

print(earthquakes.to_string(index=False))

print("\nTotal earthquakes:", len(earthquakes))

print("\nData saved to india_earthquakes.csv")


