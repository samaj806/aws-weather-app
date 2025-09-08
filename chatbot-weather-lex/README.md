# Chatbot Weather App (Amazon Lex + Lambda)

This is the **chatbot version** of the Weather App built using **Amazon Lex** and **AWS Lambda**.  
The chatbot understands user queries (e.g., "What's the weather in Paris tomorrow?") and returns results via the **OpenWeatherMap API**.

---

## Files
- `lambda_handler.py` → Lambda function to handle Lex events.  
- `requirements.txt` → Python dependencies (e.g., requests).  

---

## How to Deploy
1. Create a Lambda function in AWS.  
2. Upload `lambda_handler.py` and dependencies.  
3. Set the handler as:
lambda_handler.lambda_handler
4. In Amazon Lex, create an intent `GetWeather`.  
5. Add slots:
- `City` → `AMAZON.City`  
- `Date` → `AMAZON.Date`  
6. Integrate the Lex bot with the Lambda function.  

---

## Example Interaction
User: What's the weather in Lagos tomorrow?
Bot: The temperature in Lagos tomorrow will be 30°C with scattered clouds.