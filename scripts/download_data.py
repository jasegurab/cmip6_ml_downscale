import cdsapi
import os

def get_api_key(filepath="my.api"):
    """Reads the API key from a file."""
    try:
        with open(filepath, "r") as f:
            for line in f:
                if line.startswith("CDS_API_KEY="):
                    return line.split("=")[1].strip()
    except FileNotFoundError:
        print(f"Error: API key file not found at {filepath}")
        exit()
    except Exception as e:
        print(f"Error reading API key from file: {e}")
        exit()
    return None  # Should not reach here if the file exists and is formatted correctly

# Get the API key from the file
api_key = get_api_key()

if api_key is None:
    print("Error: CDS_API_KEY not found in .api file.")
    exit()

c = cdsapi.Client(key=api_key, config_file=os.path.expanduser("~/.cdsapirc"))  # Explicitly specify config file

c.retrieve(
    'reanalysis-era5-single-levels',
    {
        'product_type': 'reanalysis',
        'variable': '2m_temperature',
        'year': '2020',
        'month': '01',
        'day': [1],
        'time': [f'{h:02d}:00' for h in range(0, 24, 6)],
        'area': [62, -12, 64, -8],
        'grid': [0.25, 0.25],
        'format': 'netcdf',
    },
    'era5_temperature_2020_01_small.nc'
)
