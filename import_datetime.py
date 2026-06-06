import datetime
import json

def convertFromFormat1(jsonObject):
    """
    Converts format 1 to the unified target telemetry format.
    Format 1 provides a combined location string and natively uses 
    timestamp in milliseconds since epoch.
    """
    # Split the location string 'country/city/area/factory/section' into its respective components
    location_parts = jsonObject['location'].split('/')
    
    # Construct the unified target format structure
    result = {
        'deviceID': jsonObject['deviceID'],
        'deviceType': jsonObject['deviceType'],
        'timestamp': jsonObject['timestamp'],
        'location': {
            'country': location_parts[0],
            'city': location_parts[1],
            'area': location_parts[2],
            'factory': location_parts[3],
            'section': location_parts[4]
        },
        'data': {
            'status': jsonObject['operationStatus'],
            'temperature': jsonObject['temp']
        }
    }
    return result

def convertFromFormat2(jsonObject):
    """
    Converts format 2 to the unified target telemetry format.
    Format 2 provides a separate nested device object and separate location fields, 
    but provides the timestamp as an ISO-8601 string that must be converted.
    """
    # Parse the ISO timestamp format string (e.g., "2022-10-12T14:30:00.000Z")
    # Handling potential trailing 'Z' or variations in timezone syntax safely
    iso_str = jsonObject['timestamp'].replace('Z', '+00:00')
    dt = datetime.datetime.fromisoformat(iso_str)
    
    # Convert datetime object to milliseconds since epoch
    timestamp_ms = round(dt.timestamp() * 1000)
    
    # Construct the unified target format structure
    result = {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': timestamp_ms,
        'location': {
            'country': jsonObject['country'],
            'city': jsonObject['city'],
            'area': jsonObject['area'],
            'factory': jsonObject['factory'],
            'section': jsonObject['section']
        },
        'data': jsonObject['data']
    }
    return result
