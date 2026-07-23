# 🚀 BenefitIQ – AI-Powered Benefit Utilization Analytics Platform

> An end-to-end analytics platform that identifies underutilized credit card benefits, predicts customer utilization risk using Machine Learning, and generates personalized AI recommendations with downloadable PDF reports.

---

## 📌 Overview

BenefitIQ helps financial institutions improve customer engagement by analyzing benefit utilization patterns and identifying missed opportunities.

The platform combines **Machine Learning**, **Data Analytics**, and **Interactive Dashboards** to provide actionable customer insights through a modern web application.

---

## ✨ Key Features

- 📊 Interactive Analytics Dashboard
- 🤖 AI-powered Risk Prediction (Low / Medium / High / Critical)
- 👤 Customer Search & Insights
- 🎁 Benefit Utilization Analysis
- 💡 Personalized AI Recommendations
- 📄 Automatic PDF Report Generation
- ☁️ Google BigQuery Integration
- ⚡ FastAPI REST APIs
- 🎨 Modern React Dashboard

---

# 🏗️ System Architecture

```
                 React + Vite
                      │
        ─────────────────────────
                      │
              FastAPI Backend
                      │
      ┌───────────────┼───────────────┐
      │               │               │
 ML Prediction   Benefit Engine   Report Engine
(XGBoost)        Recommendation     PDF Reports
      │               │               │
      └───────────────┼───────────────┘
                      │
              Google BigQuery
```

---

# 🛠️ Tech Stack

## Frontend

- React
- Vite
- JavaScript
- CSS

## Backend

- Python
- FastAPI
- REST APIs

## Machine Learning

- XGBoost
- scikit-learn
- Pandas
- NumPy

## Database & Cloud

- Google BigQuery
- CSV Data Pipeline

## Reporting

- ReportLab

---

# 📸 Application Screenshots

## 1️⃣ Analytics Dashboard

![Dashboard](screenshots/01-dashboard-overview.png)

---

## 2️⃣ Dashboard Analytics

![Analytics](screenshots/02-analytics-dashboard.png)

---

## 3️⃣ Customer Insights

![Customer](screenshots/03-customer-insights.png)

---

## 4️⃣ Benefits Overview

![Benefits](screenshots/04-benefits-overview.png)

---

## 5️⃣ AI Insights

![AI](screenshots/05-ai-insights.png)

---

## 6️⃣ Settings & Report Generation

![Settings](screenshots/06-settings-page.png)

---
# 🎥 Project Demonstration

Watch the complete walkthrough of BenefitIQ showcasing:

- Analytics Dashboard
- Customer Search
- AI Risk Prediction
- Benefit Utilization Analysis
- Personalized Recommendations
- PDF Report Generation

📹 Available inside:

```
demo/benefitiq-project-demo.mp4
```

---

# 📄 AI Generated Customer Reports

BenefitIQ automatically generates personalized PDF reports for customers across different risk levels.

Each report contains:

- Customer Profile
- Risk Prediction
- Prediction Confidence
- Executive Summary
- Benefit Utilization
- AI Recommendations

### Included Examples

🟢 Low Risk Customer

🟡 Medium Risk Customer

🟠 High Risk Customer

🔴 Critical Risk Customer


Available inside:

```
sample-reports/
```

---

# 📂 Project Structure

```
benefitiq-analytics-platform/
│
├── backend/
├── frontend/
├── dashboard/
├── data/
├── screenshots/
├── sample-reports/
├── demo/
├── README.md
└── requirements.txt
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/SINCHANA-2986/benefitiq-analytics-platform.git
```

---

## Backend

```bash
pip install -r requirements.txt

uvicorn backend.main:app --reload
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

---

# 📈 Future Enhancements

- User Authentication
- Role-Based Access Control
- Real-time Streaming Analytics
- Cloud Deployment
- LLM-powered Benefit Assistant
- Email Notifications
- Mobile Responsive Dashboard

---

# 👩‍💻 Author

**Sinchana Shekhar**

Computer Science Engineer

AI • Machine Learning • Data Analytics  •Data Visualization • Backend Development • Frontend Development

GitHub:
https://github.com/SINCHANA-2986

---

## ⭐ If you found this project useful, consider giving it a star!


