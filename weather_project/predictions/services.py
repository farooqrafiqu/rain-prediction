import requests
from django.conf import settings
from datetime import datetime

def get_rain_prediction(location, date_str):
    try:
        if isinstance(date_str, str):
            date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        api_key = settings.OPENWEATHER_API_KEY
        base_url = "https://api.openweathermap.org/data/2.5/forecast"
        
        params = {
            'q': location,
            'appid': api_key,
            'units': 'metric'
        }
        
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        rain_data = []
        for forecast in data['list']:
            if date_str in forecast['dt_txt']:
                rain = forecast.get('rain', {}).get('3h', 0)
                rain_data.append({
                    'time': forecast['dt_txt'],
                    'rain_probability': rain
                })
        
        return {
            'location': location,
            'date': date_str,
            'predictions': rain_data,
            'source': 'OpenWeatherMap'
        }
    
    except requests.RequestException as e:
        return {
            'error': str(e),
            'location': location,
            'date': date_str
        }