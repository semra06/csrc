Week-4 Homework: Customer Service Request Classification System
# Homework Assignment: Customer Service Request Classification System

## Objective
Develop a customer service system that:
1. Classifies and prioritizes customer service requests using LangChain agents and Google Gemini AI.
2. Processes customer requests from CSV file using pandas.
3. Uses single request processing in a loop (no batch API).
4. Automatically tags requests by category and assigns priority levels.
5. Stores classified requests and processing results in a PostgreSQL database in 2 different tables.

## Requirements

### 1. Dataset
The dataset contains customer service requests from various channels:

```csv
ticket_id,customer_id,channel,request_text,timestamp
REQ001,CUST_789,email,"My internet connection has been down for 3 days. This is urgent!",2024-11-15T09:15:00
REQ002,CUST_456,chat,"I want to upgrade my plan to include more data. What options do you have?",2024-11-15T10:30:00
REQ003,CUST_123,phone,"Billing error on my account. I was charged twice for the same service.",2024-11-15T11:45:00
REQ004,CUST_321,email,"Thank you for the excellent service! Just wanted to give positive feedback.",2024-11-15T13:20:00
REQ005,CUST_654,chat,"Password reset not working. I've tried multiple times but no email received.",2024-11-15T14:50:00
REQ006,CUST_987,phone,"System is running very slow today. Can't access my dashboard.",2024-11-15T15:30:00
REQ007,CUST_135,email,"I received a suspicious login alert. Is my account secure?",2024-11-15T16:45:00
REQ008,CUST_246,chat,"Can you help me find the best plan for my small business?",2024-11-15T17:20:00
REQ009,CUST_357,phone,"Monthly subscription fee seems too high compared to competitors.",2024-11-15T18:10:00
REQ010,CUST_468,email,"Love the new features! The mobile app update is fantastic.",2024-11-15T19:00:00
```

### 2. Request Classification Schema
| Field           | Type     | Description                                       |
|-----------------|----------|---------------------------------------------------|
| ticket_id       | string   | Unique identifier for the service request         |
| customer_id     | string   | Customer identifier                               |
| channel         | string   | Communication channel (email/chat/phone)         |
| request_text    | string   | Original customer request content                 |
| category        | string   | Request category (technical/billing/sales/feedback) |
| priority        | string   | Priority level (low/medium/high/urgent)          |
| tags            | list     | Relevant tags extracted from request              |
| estimated_resolution_time | int | Estimated time to resolve in hours        |
| confidence      | float    | Classification confidence score (0.0-1.0)        |
| timestamp       | datetime | When the request was processed                    |

### 3. System Functionality

#### a. Data Processing
- **Read CSV File**:
  - No batch processing - handle one request at a time in a simple loop

- **Single Request Processing**:
  - Use LangChain agent with Gemini to classify category, assign priority, extract tags
  - Return both customer request record and classification record

#### b. Database Operations
- **Two Database Inserts per Request**:
  - INSERT 1: Save original request to `customer_requests` table
  - INSERT 2: Save AI classification results to `request_classifications` table
  - Both linked by `ticket_id`

### 4. Technical Requirements
- **Database**: Use PostgreSQL with SQLModel tables:
  - `customer_requests`: id, ticket_id, customer_id, channel, request_text, created_at
  - `request_classifications`: id, ticket_id, category, priority, tags, estimated_resolution_time, confidence, processed_at

- **Framework**: Use Python with SQLModel for database operations
- **Data Processing**: Use pandas to read CSV file
- **LangChain Integration**:
  - Use LangChain agents with `create_agent` function
  - Google Gemini AI (`gemini-2.5-flash-lite`) for classification
  - Structured output with Pydantic models for consistent results
  - Proper error handling for API rate limits and network issues

- **Processing Approach**:
  - NO batch processing APIs
  - Use single request processing in a simple loop
  - Process one row at a time from pandas DataFrame
  - Individual error handling per request

### 5. Deliverables
- Complete Python application.

- Required files:
  - `models.py` - SQLModel database schemas
  - `db_operations.py` - Database functions 
  - `main.py` - Main processing logic with pandas
  - `requirements.txt` - Dependencies including pandas
  - `sample_requests.csv` - Test data file
  - screen shots of select queries of database tables.

- Setup instructions including:
  - Environment variables (.env configuration)
  - PostgreSQL Docker setup commands
  - Google API key configuration guide
  - Dependencies installation (requirements.txt)

### 6. Expected Database Results

After processing customer requests, you should have two related tables:

**Table 1: `customer_requests`**
```sql
SELECT * FROM customer_requests LIMIT 4;
```
| id | ticket_id | customer_id | channel | request_text | created_at |
|----|-----------|-------------|---------|--------------|------------|
| 1  | REQ001    | CUST_789    | email   | My internet connection has been down for 3 days. This is urgent! | 2024-11-15 09:15:00 |
| 2  | REQ002    | CUST_456    | chat    | I want to upgrade my plan to include more data. What options do you have? | 2024-11-15 10:30:00 |
| 3  | REQ003    | CUST_123    | phone   | Billing error on my account. I was charged twice for the same service. | 2024-11-15 11:45:00 |
| 4  | REQ004    | CUST_321    | email   | Thank you for the excellent service! Just wanted to give positive feedback. | 2024-11-15 13:20:00 |

**Table 2: `request_classifications`**
```sql
SELECT * FROM request_classifications LIMIT 4;
```
| id | ticket_id | category | priority | tags | estimated_resolution_time | confidence | processed_at |
|----|-----------|----------|----------|------|---------------------------|------------|--------------|
| 1  | REQ001    | technical | urgent  | ["internet connection", "down"] | 24 | 0.9 | 2024-11-15 09:15:01 |
| 2  | REQ002    | sales    | low     | ["plan upgrade", "more data"] | 1 | 0.9 | 2024-11-15 10:30:01 |
| 3  | REQ003    | billing  | high    | ["billing error", "double charge"] | 2 | 0.9 | 2024-11-15 11:45:01 |
| 4  | REQ004    | feedback | low     | ["excellent service", "positive feedback"] | 1 | 0.9 | 2024-11-15 13:20:01 |

### 7. Classification Categories

- **technical**: Technical issues, bugs, system problems
- **billing**: Payment issues, billing questions, account charges  
- **sales**: Product inquiries, upgrades, new purchases
- **feedback**: Complaints, compliments, suggestions

### 8. Priority Levels

- **urgent**: Service outages, critical failures, security issues
- **high**: Important business impact, multiple users affected
- **medium**: Standard issues, single user impact
- **low**: General questions, minor issues, feedback

### 9. Evaluation Criteria
- **Functionality**: All processing functions work correctly with proper classification
- **Data Processing**: Effective use of pandas for CSV reading and row-by-row processing
- **LangChain Integration**: Effective use of agents, structured output, and error handling
- **Database Design**: Well-designed schema with proper relationships and two-table structure
- **Code Quality**: Clean, documented code following Python and SQLModel best practices
- **Error Handling**: Robust handling of API limits, invalid inputs, and database errors
- **Processing Approach**: Simple single-request processing in loop (no complex batch operations)



  


Python main.py çalıştırdım.
