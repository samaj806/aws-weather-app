import json
import requests
import logging

# Set up logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    city = event.get('queryStringParameters', {}).get('city', 'London')  # Default city is London
    api_key = 'Insert_API_Key'  # Replace with your OpenWeatherMap API key
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

    logger.info(f"Fetching weather for city: {city}")  # Log the city being requested

    try:
        # Make a GET request to the weather API
        response = requests.get(url)
        data = response.json()

        logger.info(f"Weather data: {data}")  # Log the data returned from the weather API

        return {
            'statusCode': 200,
            'body': json.dumps({
                'city': data['name'],
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity'],
            }),
        }

    except Exception as e:
        logger.error(f"Error fetching weather data: {str(e)}")  # Log any errors
        return {
            'statusCode': 500,
            'body': json.dumps({
                'message': 'Error fetching weather data',
                'error': str(e),
            }),
        }