# 🌦️ AWS Weather App Projects

This repository contains two projects that demonstrate building and improving a **Weather Application** on AWS.  
The app started simple (serverless API) and was later improved with a **chatbot interface** using Amazon Lex.

## 📌 Projects

### 1. Serverless Weather App (Lambda + HTTP API)
- Built using **AWS Lambda (Python)** and **API Gateway (HTTP API)**.  
- Fetches weather data from the **OpenWeatherMap API**.  
- Endpoint returns JSON response with temperature and condition for a given city.  
- Demonstrates **serverless architecture** with no servers to manage.  

📖 Documentation: [HackMD Blog Post](https://hackmd.io/@ajsammy/aws-serverless-weather-app)  

### 2. Chatbot Weather App (Amazon Lex + Lambda)
- Extended the serverless weather app by adding a **chatbot interface**.  
- Built using **Amazon Lex** with slots for **City** and **Date**.  
- Integrated with **AWS Lambda (Python)** to fetch weather info and return conversational responses.  
- Users can ask natural questions like:  
  - "What's the weather in Lagos today?"  
  - "What’s the weather in London tomorrow?"  

📖 Documentation: [HackMD Blog Post](https://hackmd.io/@ajsammy/aws-lex-chatbot-weather)  


## ⚙️ Technologies Used
- **AWS Lambda** (Python runtime)  
- **API Gateway (HTTP API)**  
- **Amazon Lex**  
- **OpenWeatherMap API**  
- **CloudWatch Logs**  


## 🔮 Future Improvements 
- Cache results in **DynamoDB** to reduce API calls.  
- Deploy chatbot to **Slack or a web app** using Lex integration.  


## 📖 Documentation
- [Serverless Weather App (HackMD)](https://hackmd.io/@ajsammy/aws-serverless-weather-app) 
- [Chatbot Weather App (HackMD)](https://hackmd.io/@ajsammy/aws-lex-chatbot-weather)  
