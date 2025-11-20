# 🚀 Smart Procurement Agent  
### Autonomous Inventory Risk Detection & Supplier Email Drafting using Google Sheets + Gemini AI

![Banner](https://github.com/user/repo/assets/banner.png)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue" />
  <img src="https://img.shields.io/badge/Google-Gemini--2.5--Flash-green" />
  <img src="https://img.shields.io/badge/Google%20Sheets-API-yellow" />
  <img src="https://img.shields.io/badge/AI%20Agents-Capstone%202025-red" />
</p>

---

## 📌 Overview  
The **Smart Procurement Agent** is an autonomous AI system that analyzes inventory data, predicts stock-out risks, and drafts professional procurement emails — all powered by **Google Sheets + Gemini AI**.

This project was created as a part of the **Google AI Agents Intensive Capstone (Nov 2025)**.

Manual procurement is slow, reactive, and error-prone. This agent turns the process into a **fast, proactive, autonomous workflow**.

---

# 🎯 Key Capabilities

### ✅ 1. Real-Time Inventory Analysis  
- Reads product data directly from Google Sheets  
- Calculates *days until stock-out*  
- Flags items below the safety threshold  
- Groups items by supplier

### ✅ 2. Autonomous Reasoning & Drafting (LLM-powered)  
Uses **Gemini 2.5 Flash** to generate:  
- Inventory risk summary  
- Supplier-specific procurement emails  
- Clear, formal communication copy

### ✅ 3. Automated Logging  
Every run is logged into a separate Google Sheet tab including:  
- Timestamp  
- Total items  
- At-risk items  
- Threshold days  
- Notes

### ✅ 4. One-Command Operation  
Run everything with:

```bash
python -m app.cli run-check
