# Kia Showrooms Scraper Using Scrapy

## 📖 Overview

This project is a Python-based web scraping solution developed using Scrapy to extract Kia showroom information from online sources. The scraper collects structured showroom data and processes it efficiently for analysis and business use.

The project demonstrates real-world scraping techniques, data extraction, structured data processing, and scalable Scrapy project architecture.

---

## 🚀 Features

* Web scraping using Scrapy
* Automated showroom data extraction
* Structured JSON output
* Pagination handling
* Error handling and logging
* Scalable Scrapy architecture

---

## 🛠️ Technologies Used

* Python
* Scrapy
* JSON
* XPath
* Logging

---

## 📊 Extracted Data

* Showroom Name
* Dealer Name
* Address
* City
* State
* Contact Number
* Email Address
* Showroom URL

---

## 📁 Project Structure

```text
kia-showrooms-using-scrapy/
│
├── scrapy.cfg
├── requirements.txt
├── README.md
│
└── kia_showrooms/
    │
    ├── __init__.py
    ├── items.py
    ├── middlewares.py
    ├── pipelines.py
    ├── settings.py
    │
    └── spiders/
        │
        ├── __init__.py
        └── kia_showrooms.py
```

---

## ⚡ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Spider

```bash
scrapy crawl kia_showrooms
```

---

## 📂 Output

```bash
scrapy crawl kia_showrooms -o kia_showrooms.json
```

---

## 🎯 Learning Outcomes

* Scrapy Framework
* XPath Data Extraction
* JSON Data Processing
* Spider Development
* Error Handling and Logging
* Scalable Scraping Architecture

---

## 👨‍💻 Author

Vishal Kushvanshi

### 🔗 GitHub Profiles

💼 Professional Work:
https://github.com/vishal-kushvanshi-2508

📚 Practice Projects & Learning:
https://github.com/vishal-2508

