# Price Change Notifier

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![CI](https://img.shields.io/github/actions/workflow/status/user/price-change-notifier/ci.yml?branch=main)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)

**Price Change Notifier** is a high-performance, scheduled monitoring utility designed to track e-commerce product prices. By automating the extraction and analysis of pricing data, it ensures you never miss a price drop, providing actionable insights through a persistent historical database and real-time alerting.

---

## 🎯 Problem Statement & Target Audience
**The Problem:** Manual price tracking across multiple e-commerce platforms is inefficient and prone to human error. Missing a fleeting price drop results in significant financial loss for procurement teams and individual consumers alike.

**Target Audience:** 
* **Procurement Specialists:** Monitoring bulk purchase costs across vendors.
* **Smart Consumers:** Tracking high-ticket items for optimal entry points.
* **Data Analysts:** Collecting longitudinal pricing data for market research.

---

## ✨ Key Features
* **Modular Scraping:** Extensible `BeautifulSoup4` modules designed for site-specific HTML parsing.
* **Strict Validation:** `Pydantic`-based data models ensuring normalized price structures across heterogeneous sources.
* **Scheduled Automation:** Robust job management via `APScheduler` for precise polling intervals.
* **Rich CLI Interface:** Real-time terminal monitoring of crawl status, system health, and alert history.

---

## 🏗️ Architecture & System Design
The system follows a decoupled architecture to ensure scalability and maintainability:

* `src/models.py`: Defines the domain schemas (Product, PriceHistory, ScraperConfig).
* `src/core.py`: Orchestrates the `APScheduler` engine and business logic.
* `src/api.py`: FastAPI interface for external management and data retrieval.
* `src/main.py`: The Rich-powered CLI entrypoint.
* `src/scraper.py`: Logic for parsing target HTML selectors.
* `src/database.py`: SQLite persistence layer for historical tracking.

---

## 🛠️ Technology Stack
* **Language:** Python 3.10+
* **Scraping:** BeautifulSoup4, Requests
* **Validation:** Pydantic
* **Scheduling:** APScheduler
* **CLI:** Rich
* **Database:** SQLite
* **API:** FastAPI

---

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/price-change-notifier.git
   cd price-change-notifier
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## ⚙️ Environment Variables
Copy the example configuration and update your credentials:
```bash
cp .env.example .env
```
*Required variables include database paths, notification service API keys (e.g., SendGrid/Webhook URLs), and polling frequency settings.*

---

## 💻 Usage

### CLI Commands
Start the monitoring engine:
```bash
python -m src.main --start
```
View tracked products:
```bash
python -m src.main --list
```

### API Endpoints
Once the application is running, the API is available at `http://localhost:8000`:
* `GET /products`: List all tracked items.
* `POST /products`: Add a new URL for tracking.
* `GET /history/{product_id}`: Retrieve historical price fluctuations.

---

## 🧪 Automated Testing
Run the test suite to ensure system integrity:
```bash
pytest tests/
```

---

## 📂 Project Structure
```text
.
├── src/
│   ├── __init__.py
│   ├── api.py          # FastAPI routes
│   ├── core.py         # Scheduler & Logic
│   ├── database.py     # SQLite CRUD
│   ├── main.py         # CLI Entrypoint
│   ├── models.py       # Pydantic schemas
│   └── scraper.py      # BS4 logic
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   └── test_core.py
├── .env.example
├── requirements.txt
└── README.md
```

---

## 🗺️ Roadmap
- [ ] **Browser Automation:** Integrate Playwright for dynamic JS-rendered pages.
- [ ] **Notification Channels:** Add support for Telegram and Slack bots.
- [ ] **Analytics Dashboard:** Build a frontend visualization layer for price trends.
- [ ] **Proxy Rotation:** Implement rotating proxies to prevent IP blocking.

---

## 📜 License
Distributed under the **MIT License**. See `LICENSE` for more information.