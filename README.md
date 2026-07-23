# BenefitIQ – AI-Powered Benefit Utilization Analytics Platform

## Overview

BenefitIQ is an AI-powered analytics platform that helps financial institutions identify underutilized customer benefits and generate personalized recommendations. The platform combines machine learning, data analytics, and interactive dashboards to improve customer engagement and maximize benefit utilization.

## Features

- AI-powered customer risk prediction using XGBoost
- Personalized benefit recommendations
- Customer profile and utilization insights
- Interactive analytics dashboard
- PDF report generation
- BigQuery integration for scalable analytics
- Modern React frontend with responsive UI

## Tech Stack

### Frontend
- React
- Vite
- JavaScript
- CSS

### Backend
- FastAPI
- Python

### Machine Learning
- XGBoost
- scikit-learn
- pandas
- NumPy

### Database & Cloud
- Google BigQuery
- CSV Data Pipeline

### Reporting
- ReportLab

## Project Structure

```text
benefitiq-analytics-platform/
│── backend/
│── frontend/
│── dashboard/
│── data/
│── reports/
│── requirements.txt
│── README.md
```

## Getting Started

### Clone the repository

```bash
git clone https://github.com/SINCHANA-2986/benefitiq-analytics-platform.git
cd benefitiq-analytics-platform
```

### Install backend dependencies

```bash
pip install -r requirements.txt
```

### Run backend

```bash
uvicorn backend.main:app --reload
```

### Run frontend

```bash
cd frontend
npm install
npm run dev
```

## Future Enhancements

- User authentication
- Real-time analytics
- Cloud deployment
- Advanced recommendation engine
- Automated email notifications

## Author

**Sinchana Shekhar**


