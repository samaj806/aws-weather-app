import json
import requests
import logging

# Set up basic logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Function to validate the slots (Location and Date)
def validate(slots):
    # Validate Location Slot
    if not slots['Location']:
        logger.error("Location slot is empty")
        return {
            'isValid': False,
            'violatedSlot': 'Location',
            'message': 'Please provide a valid location (city).'
        }
        
    # Validate Date Slot
    if not slots['Date']:
        logger.error("Date slot is empty")
        return {
            'isValid': False,
            'violatedSlot': 'Date',
            'message': 'Please provide a valid date.'
        }

    return {'isValid': True}

# Function to fetch weather data from OpenWeather API
def get_weather(location):
    api_key = "Insert_API_key"  # Replace with your actual API key from OpenWeather 
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    
    # Construct the full URL
    complete_url = f"{base_url}q={location}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(complete_url)
        response.raise_for_status()  # Raise error for bad responses
        data = response.json()

        if data['cod'] != '404':
            main = data['main']
            weather_desc = data['weather'][0]['description']
            temp = main['temp']
            logger.info(f"Weather in {location}: {weather_desc} with {temp}°C")
            return f"The weather in {location} is {weather_desc} with a temperature of {temp}°C."
        else:
            logger.error(f"City {location} not found.")
            return "Sorry, I couldn't find the weather for that location."
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching weather data for {location}: {e}")
        return "Sorry, there was an issue fetching the weather data. Please try again later."

# Lambda handler function
def lambda_handler(event, context):
    try:
        # Extract slots and intent from event
        if 'sessionState' in event:
            slots = event['sessionState']['intent']['slots']
            intent = event['sessionState']['intent']['name']
            invocation_source = event['invocationSource']
        else:
            logger.error("Event format error: 'sessionState' not found")
            return {
                "messages": [
                    {
                        "contentType": "PlainText",
                        "content": "There was an error with the event format."
                    }
                ]
            }

        logger.info("Received request from Lex")
        logger.info(f"Intent: {intent}, Slots: {slots}")
        
        # Log the slot values before validation
        logger.info(f"Slots before validation: {slots}")
        
        # If Date or Location are None, log the issue
        if not slots['Date'] or not slots['Location']:
            logger.error("One or both slots are empty. Date: {}, Location: {}".format(slots['Date'], slots['Location']))

        # Validate the slots
        validation_result = validate(slots)
        
        # If the source is DialogCodeHook, we perform slot validation
        if invocation_source == 'DialogCodeHook':
            if not validation_result['isValid']:
                # If validation fails, Lex will ask for the missing slot
                response = {
                    "sessionState": {
                        "dialogAction": {
                            'slotToElicit': validation_result['violatedSlot'],
                            "type": "ElicitSlot"
                        },
                        "intent": {
                            'name': intent,
                            'slots': slots
                        }
                    },
                    "messages": [
                        {
                            "contentType": "PlainText",
                            "content": validation_result['message']
                        }
                    ]
                }
                return response
            
            else:
                # If both slots are valid, proceed to fetch weather info
                location = slots['Location']['value']['interpretedValue']
                weather_info = get_weather(location)
                
                # Send the weather response back to Lex and close the dialog
                response = {
                    "sessionState": {
                        "dialogAction": {
                            "type": "Close"  # This closes the dialog once we fulfill the intent
                        },
                        "intent": {
                            'name': intent,
                            'slots': slots,
                            'state': 'Fulfilled'
                        }
                    },
                    "messages": [
                        {
                            "contentType": "PlainText",
                            "content": weather_info
                        }
                    ]
                }
                return response
        
        # Fulfillment logic after all slots are filled (This should now be triggered)
        if invocation_source == 'FulfillmentCodeHook':
            response = {
                "sessionState": {
                    "dialogAction": {
                        "type": "Close"  # Close the dialog once the slots are fulfilled and weather info is provided
                    },
                    "intent": {
                        'name': intent,
                        'slots': slots,
                        'state': 'Fulfilled'
                    }
                },
                "messages": [
                    {
                        "contentType": "PlainText",
                        "content": "Thanks! I have fetched the weather information for you."
                    }
                ]
            }
            return response
    except Exception as e:
        logger.error(f"Error processing request: {e}")
        return {
            "messages": [
                {
                    "contentType": "PlainText",
                    "content": "There was an error processing your request. Please try again later."
                }
            ]
        }

