# 📊 Werkstudent Job Market Analyzer

Which skills do companies in Hannover actually ask for in IT Werkstudent jobs? This project collects job ads, stores them in a SQL database, analyzes them with Python and uses an LLM to extract skills and match them against a CV.

> 🚧 **Work in progress.** I'm building this step by step. Follow the roadmap below!

## ✨ Planned features
- 🗃️ Store job ads in a **SQLite** database (title, company, city, language, skills)
- 🧹 Clean and analyze the data with **pandas**
- 🤖 Use an **LLM** to extract structured skills from free-text job descriptions
- 🎯 **CV matching:** how well does my profile fit each job?
- 📈 Interactive **Streamlit** dashboard

## 🛠️ Tech stack
Python · SQL (SQLite) · pandas · LLM API · Streamlit

## 🗺️ Roadmap
- [ ] **Step 1: Data collection.** Gather ~50 job ads into `data/raw/`
- [ ] **Step 2: Database.** Design the schema and load the ads into SQLite
- [ ] **Step 3: Analysis.** Top skills, English vs. German jobs, companies (notebook)
- [ ] **Step 4: AI skill extraction.** LLM turns job text into a clean skill list
- [ ] **Step 5: CV matching.** Score how well a CV fits each job
- [ ] **Step 6: Dashboard.** Streamlit app with charts and filters

## 📁 Project structure
```
werkstudent-job-analyzer/
├── data/
│   ├── raw/          # original job ads
│   └── processed/    # cleaned data
├── notebooks/        # exploration & analysis
├── src/              # Python code (database, extraction, matching)
├── app.py            # Streamlit dashboard (later)
├── requirements.txt
└── README.md
```

## 🚀 Getting started
```bash
git clone https://github.com/amirajnh/werkstudent-job-analyzer.git
cd werkstudent-job-analyzer
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 👩‍💻 Author
**Amira**, CS student at Leibniz Universität Hannover · [GitHub](https://github.com/amirajnh)
