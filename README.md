# Smart Price Finder – AI-Powered Grocery Price Comparison

## Overview

Smart Price Finder is a cloud-native, AI-powered application designed to help users compare grocery prices across stores and make informed purchasing decisions. The application leverages Google Cloud Run for scalable backend deployment and integrates AI-driven suggestions to highlight better alternatives based on price, quantity, and value.

The goal of this project is to demonstrate how modern cloud infrastructure combined with AI can simplify everyday decision-making while remaining scalable, efficient, and cost-effective.

---

## Problem Statement

Consumers often struggle to compare grocery prices effectively due to:
- Inconsistent packaging sizes across brands  
- Lack of real-time or structured comparisons  
- Time-consuming manual searches across multiple platforms  

This project addresses these challenges by providing an automated comparison workflow with AI-assisted insights.

---

## Solution Approach

Smart Price Finder provides:
- A user-friendly interface to search grocery items  
- Automated price normalization (e.g., price per unit or weight)  
- AI-generated suggestions highlighting better alternatives  
- A scalable backend deployed using Google Cloud Run  

The architecture ensures low operational overhead while supporting future feature expansion.

---

## Architecture Overview

- **Frontend**: Vue.js single-page application  
- **Backend**: Python-based API  
- **AI Integration**: AI model generates comparative suggestions and insights  
- **Cloud Infrastructure**:
  - Google Cloud Run for serverless execution  
  - Containerized deployment for portability and scalability  

---

## Key Features

- Item-based grocery price comparison  
- AI-powered alternative suggestions  
- Responsive UI with interactive result cards  
- Serverless deployment using Cloud Run  
- Fast startup time and auto-scaling backend  

---

## Technology Stack

- **Frontend**: Vue.js  
- **Backend**: Python (FastAPI)  
- **Cloud Platform**: Google Cloud Platform  
- **Deployment**: Google Cloud Run  
- **Containerization**: Docker  
- **AI Services**: Gemini / LLM-based suggestion logic  

---

## Deployment Summary

1. Backend application is containerized using Docker  
2. Container image is pushed to Google Container Registry or Artifact Registry  
3. Service is deployed to Google Cloud Run  
4. Cloud Run automatically handles scaling, HTTPS, and traffic routing  

This approach ensures minimal infrastructure management and high availability.

---

## Current Status

The application currently supports:
- Grocery item search  
- Price normalization logic  
- AI-generated comparison suggestions  
- Cloud Run deployment with public access  

---

## Work in Progress / Future Releases

The following enhancements are planned for future iterations:

- Integration with real-time grocery APIs  
- User location-based store recommendations  
- Historical price trend visualization  
- User accounts and personalized recommendations  
- Improved AI explanation transparency  
- Observability and monitoring dashboards  
- Enhanced UI animations and accessibility improvements  

---

## Learning Outcomes

This project provided hands-on experience with:
- Designing serverless applications using Cloud Run  
- Deploying containerized services on Google Cloud  
- Integrating AI capabilities into real-world applications  
- Building scalable, production-ready cloud architectures  

---

## Repository Notes

This project is actively evolving. Code structure, UI, and AI logic may change as new features are added and optimizations are applied.
