
# AWS Lambda Template Regeneration Trigger

This project contains a standalone Python-based AWS Lambda function designed to automatically trigger document template regeneration for the DTOM (Digital Trust Operating Model) platform. It is configured to run on a 15-minute schedule to ensure master templates remain updated via LLM processing.

## 🚀 Project Overview

The Lambda function acts as an automated client. Every 15 minutes, it sends a secure `POST` request to the `policyPersonalizer` microservice. This architecture allows the heavy LLM processing and database updates to stay within your core backend while leveraging AWS for reliable scheduling.

## 🛠️ Local Setup & Prerequisites

### 1. Requirements
* Python 3.11+
* An active **ngrok** account (if your microservice is running locally)
* DTOM Backend services running (`policyPersonalizer` and `RDS`)

### 2. Environment Variables
Create a `.env` file in your local project root for testing:
```env
API_HOST=your-ngrok-id.ngrok-free.app
AUTH_TOKEN=your_owner_bearer_token_here

```

### 3. Running Locally

```bash
python3 lambda_function.py

```

---

## 🌐 Tunneling with ngrok

Since AWS Lambda cannot access `localhost` directly, use **ngrok** to create a public tunnel to your local microservice.

1. Start your local microservice (default port `8040`).
2. Run ngrok:
```bash
ngrok http 8040

```


3. Copy the Forwarding URL (e.g., `0631-...ngrok-free.app`).
4. **Important**: Use this domain as your `API_HOST` without the `https://` prefix.

---

## ☁️ AWS Lambda Deployment Instructions

### 1. Create the Function

1. Log in to the [AWS Lambda Console](https://console.aws.amazon.com/lambda).
2. Click **Create function**.
3. **Function name**: `Regenerate-CPS-Template`.
4. **Runtime**: `Python 3.11` (or `3.12`).
5. Click **Create function**.

### 2. Configure Environment Variables

1. Go to the **Configuration** tab -> **Environment variables**.
2. Click **Edit** and add:
* `API_HOST`: `your-ngrok-id.ngrok-free.app`
* `AUTH_TOKEN`: Your valid Owner Bearer Token.


3. Click **Save**.

### 3. Adjust General Configuration

LLM tasks take time. The default 3-second timeout will fail.

1. Go to **Configuration** -> **General configuration**.
2. Click **Edit**.
3. Set **Timeout** to `2 minutes`.
4. Set **Memory** to `128 MB`.
5. Click **Save**.

### 4. Deploy the Code

1. Copy the code from `lambda_function.py` in this repository.
2. Paste it into the `lambda_function.py` editor in the AWS Console.
3. Click **Deploy**.

---

## ⏱️ Setting up the 15-Minute Trigger

1. In the Lambda Designer (top of the page), click **+ Add trigger**.
2. Select **EventBridge (CloudWatch Events)**.
3. Select **Create a new rule**.
4. **Rule name**: `RegenIntervalTrigger`.
5. **Rule type**: `Schedule expression`.
6. **Schedule expression**: `rate(15 minutes)`.
7. Click **Add**.

---

## 🛑 How to Stop the Trigger

If you need to pause the automated updates to avoid unnecessary LLM costs or processing:

1. Go to the **Configuration** tab -> **Triggers**.
2. Find the **EventBridge** trigger.
3. Click **Edit** and set the state to **Disabled** (or select the trigger and click **Disable**).
4. **Alternatively**: Set the function's **Reserved Concurrency** to `0` in the Concurrency tab to act as a global kill-switch.

## 📊 Monitoring

You can view the execution history, durations, and backend responses by navigating to the **Monitor** tab and clicking **View CloudWatch logs**.





