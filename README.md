## 🚀 Live Demo

**Live Website:**  
https://shopnest-ai.onrender.com/

# ShopNest E-Commerce AI Customer Support

## Project Overview

ShopNest is an e-commerce company that receives a large number of repetitive customer-support queries related to orders, deliveries, returns, refunds, products, and complaints.

This project develops an NLP-based **Intent Classification and FAQ Chatbot** to automatically identify the customer's intent and provide an appropriate FAQ response.

The trained machine learning model is exposed through a **FastAPI REST API**, allowing customer messages to be classified in real time.

---

## Project Objectives

The main objectives of this project are:

- Classify customer-support messages into predefined intents.
- Automatically provide FAQ responses for common customer queries.
- Build a REST API using FastAPI.
- Evaluate the intent classifier using Accuracy and F1 Score.
- Create a simple and reusable customer-support automation system.

---

## Dataset

The supplied labelled dataset contains:

- **230 labelled customer-support messages**
- **6 customer-support intents**
- **2 columns: text and intent**

### Supported Intents

The six intents in the dataset are:

```text
complaint
delivery_delay
order_status
product_query
refund_enquiry
return_request
