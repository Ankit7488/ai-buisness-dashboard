# 📊 Conversational AI Business Intelligence Dashboard

An AI-powered Business Intelligence dashboard that enables users to upload sales datasets, ask questions about their data using natural language, and visualize business insights through interactive charts.

The project combines **Streamlit** for the interactive dashboard, **Pandas** for data processing, **Plotly** for data visualization, and **n8n** for workflow automation and AI integration.

---

## 🚀 Features

- 📁 **CSV Dataset Upload**
  - Upload sales and business datasets directly through the dashboard.

- 🔍 **Dataset Preview**
  - View uploaded data in an interactive table before analysis.

- 💬 **Natural Language Queries**
  - Ask questions about the uploaded dataset in simple natural language.
  - Example:
    - "Show sales by region"
    - "Which product has the highest revenue?"
    - "Show monthly sales trends"

- 📊 **Interactive Data Visualization**
  - Generate interactive charts using Plotly.
  - Supports visual analysis of categorical and numerical data.

- 🔄 **Workflow Automation**
  - Uses n8n to handle communication between the dashboard and the AI processing workflow.

- 🤖 **AI-Driven Analytics Architecture**
  - Designed to connect natural-language business queries with automated data analysis and visualization workflows.

---

## 🏗️ System Architecture

```text
                ┌─────────────────────┐
                │       User          │
                │ Upload Dataset      │
                │ Ask Natural Query   │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │     Streamlit       │
                │   Dashboard UI      │
                └──────────┬──────────┘
                           │
                           │ HTTP Request
                           ▼
                ┌─────────────────────┐
                │        n8n          │
                │ Workflow Automation │
                │      Webhook        │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │    AI Processing    │
                │ Query Interpretation│
                │   & Data Analysis   │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │  Business Insights  │
                │  & Visualizations   │
                └─────────────────────┘
