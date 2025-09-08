# Serverless Weather App (Lambda + HTTP API)

This is the **serverless version** of the Weather App built using **AWS Lambda** and **API Gateway (HTTP API)**.  
It fetches real-time weather data from the **OpenWeatherMap API**.

---

## Files
- `lambda_handler.py` → Main Lambda function code.  
- `requirements.txt` → Python dependencies (e.g., requests).  

---

## How to Deploy
1. Create a Lambda function in AWS.  
2. Upload `lambda_handler.py` and install dependencies as a layer or package.  
3. Set the handler as:
lambda_handler.lambda_handler

Copy code
4. Configure API Gateway HTTP API and Integrated it AWS Lambda


## Example Call
```bash
curl "https://{api_id}.execute-api.us-east-1.amazonaws.com/weather?city=London"

Response:

json
Copy code
{
  "city": "London",
  "temperature": 18,
  "condition": "clear sky"
}