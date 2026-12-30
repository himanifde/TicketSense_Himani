TicketSense — AI-Powered Customer Support Ticket Classification

Project Overview

TicketSense is an AI-powered customer support ticket classification and resolution prototype built for Kartly, a fictional e-commerce company.

The project uses large language models (LLMs) to classify incoming customer support tickets, recommend appropriate actions, and handle common customer service scenarios while maintaining safeguards against unverified responses.

Project Objectives

Automatically classify customer support tickets into predefined intent categories.

Compare the performance and cost of two LLMs.

Build an agent capable of taking appropriate resolution actions.

Implement verification and retry mechanisms.

Expose the solution through a FastAPI endpoint.

Evaluate accuracy, cost, reliability, and policy compliance.

Technical Approach

Models evaluated

OpenAI GPT-OSS 20B

OpenAI GPT-OSS 120B

Classification

Few-shot classification approach.

12 in-scope intent categories plus OTHER.

Dataset split: 30 DEV, 60 TEST, and 30 POOL examples.

Random seed: 42.

Agent

Tool-based resolution workflow.

Verification of actions and responses.

Retry handling and human escalation for unsuccessful cases.

API

FastAPI implementation.

/healthz health-check endpoint.

/tickets ticket-processing endpoint.

Model Evaluation Results

Metric

GPT-OSS 20B

GPT-OSS 120B

Test accuracy

96.67%

98.33%

Invalid response rate

0%

0%

Tokens per ticket

673.90

684.23

Cost per 1,000 tickets

$0.1224

$0.2453

GPT-OSS 20B was selected as the preferred classification model because it achieved the required accuracy threshold at a lower estimated cost.

Agent Evaluation

Action accuracy: 84.4%

Unverified facts sent: 0

Policy violations: 0

Verification successfully caught 2 issues.

API Testing

All 5 API tests passed, covering:

Health check.

Invalid input validation.

Successful ticket processing.

Garbage model responses.

Model failure handling.

Technology Stack

Python

Jupyter Notebook

OpenAI-compatible LLM API

Pydantic

FastAPI

Git and GitHub

How to Run

Clone this repository.

Create and activate a Python virtual environment.

Install dependencies:

pip install -r requirements.txt

Configure the required API credentials in your local environment.

Open Ticketsense_HimaniGarkoti.ipynb in Jupyter Notebook or VS Code.

Execute the notebook cells in order.

Note: API credentials are not included in this repository. Configure your own API key locally before running cells that require live model access.

Project Deliverable

The completed notebook contains the implementation, experiments, evaluation results, agent workflow, and API tests.
