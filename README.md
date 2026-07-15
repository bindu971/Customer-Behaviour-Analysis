<p align="center">
  <h1 align="center">Customer Behaviour Analysis & AI-Driven Recommendation System</h1>
  <p align="center">
    <strong>A Django-based web application that analyzes customer behavior using data mining techniques and generates product recommendations using machine learning.</strong>
  </p>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Django-2.1.7-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django Version">
  <img src="https://img.shields.io/badge/Pandas-1.3.5-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas Version">
  <img src="https://img.shields.io/badge/NumPy-1.20.3-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy Version">
  <img src="https://img.shields.io/badge/scikit--learn-1.0.2-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-Learn Version">
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL Database">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/github/stars/your-username/customer-behaviour-analysis-ai?style=for-the-badge" alt="GitHub Stars">
  <img src="https://img.shields.io/github/forks/your-username/customer-behaviour-analysis-ai?style=for-the-badge" alt="GitHub Forks">
</p>

---

## 🔧 Key Engineering Enhancements

> [!NOTE]  
> **Key Architecture & Reliability Fixes Applied:**
> - **SQL Injection Vulnerabilities Patched**: Parametrized raw queries inside the view handlers to prevent malicious input executions.
> - **Race Conditions Resolved**: Replaced thread-unsafe global states with clean Django HTTP session variables.
> - **Thread-Safe Graph Rendering**: Configured Matplotlib to utilize the non-interactive `Agg` backend and ensured figures are explicitly closed to prevent memory leaks.
> - **Logical Algorithm Fixes**: Corrected data duplication processing errors to ensure cosine similarity matrices evaluate text tokens accurately.

---

## 📖 Table of Contents
1. [Project Overview](#-project-overview)
2. [Core Architecture & Flow](#-core-architecture--flow)
3. [Key Features](#-key-features)
4. [Technology Stack](#-technology-stack)
5. [Folder Structure](#-folder-structure)
6. [Interactive Visualizations](#-interactive-visualizations)
7. [AI & Recommendation Pipeline](#-ai--recommendation-pipeline)
8. [Installation & Setup](#-installation--setup)
9. [Usage Guide](#-usage-guide)
10. [Roadmap & Improvements](#-roadmap--improvements)
11. [License](#-license)

---

## 🌟 1. Project Overview

### Business Problem
E-commerce platforms need to understand customer purchasing behavior to increase sales, improve customer retention, and optimize inventories. However, analyzing raw user logs and making sense of demographical patterns manually is slow and inefficient.

### Solution
This application builds a centralized dashboard that parses customer interaction datasets (tracking demographical data, spending power, and categories). It translates this data into:
- Multi-dimensional demographic charts detailing transaction rates.
- Natural Language Processing (NLP) matched category recommendations to help users find relevant products.

### Benefits
- **Data-Driven Insights**: Permits fast analysis of buyer behavior based on age bounds, locations, and spending patterns.
- **Improved Customer Engagement**: Automates product suggestions using similarity mappings.
- **Fast Local Run**: Relies on a direct SQL structure with clean session memory allocation.

---

## 🚀 2. Key Highlights

- **✅ Customer Registration**: Safely adds user credential entries to database registration logs.
- **✅ User Authentication**: Checks profile credentials using parameterized SQL strings.
- **✅ Dataset Loading**: Ingests `Dataset.csv` using Pandas, rendering transaction parameters in real-time.
- **✅ Customer Behaviour Analysis**: Permits filtering interaction logs dynamically based on customer age parameters.
- **✅ Data Visualization**: Generates location pie charts, purchase frequency lines, gender-based comparison bars, and spending distributions.
- **✅ AI Recommendation Engine**: Vectorizes product preferences using `CountVectorizer` and computes pairwise `cosine_similarity`.
- **✅ MySQL Database**: Stores registration parameters securely.

---

## 🏗️ 3. Architecture Diagram

The system architecture and user data flow is structured as follows:

```mermaid
graph TD
    User[Customer Browser] <-->|HTTP Requests| DjangoApp[Django Web Server]
    DjangoApp <-->|Sessions / SQL| DB[(MySQL Database)]
    DjangoApp -->|CSV Reader| Dataset[(Dataset.csv)]
    Dataset -->|Dataframe Slices| Pandas[Pandas Parser]
    Pandas -->|Feature Matrices| ML[Scikit-Learn ML Similarity]
    Pandas -->|Plot Renderings| Visualization[Matplotlib / Seaborn Visualizer]
    ML -->|Suggestions| Recommendations[Product Suggestions UI]
```

---

## 💻 4. Technology Stack

| Stack Layer | Technology | Version | Description |
| :--- | :--- | :--- | :--- |
| **Language** | Python | 3.7+ | Backend programming logic |
| **Web Framework** | Django | 2.1.7 | URL routing, MVT structure, session management |
| **Database** | MySQL | 5.7+ / 8.0+ | Stores login and registration records |
| **Data Engineering** | Pandas | 1.3.5 | Ingests, parses, and slices transaction tables |
| **Scientific Computing** | NumPy | 1.20.3 | Numerical matrix operations |
| **Machine Learning** | Scikit-Learn | 1.0.2 | Count Vectorizer & Cosine Similarity models |
| **Visual Charts** | Matplotlib / Seaborn | 3.1.1 / 0.10.1 | Line plots, bar charts, pie charts, distribution graphs |
| **Database Driver** | PyMySQL | 0.9.3 | Connects views directly to the MySQL instance |

---

## 🔄 5. Project Workflow

```mermaid
sequenceDiagram
    autonumber
    actor User as E-commerce Customer
    participant Views as views.py
    participant DB as MySQL DB
    participant CSV as Dataset.csv
    
    User->>Views: Submit Login / Signup Form
    Views->>DB: Query / Insert Credentials (Parameterized)
    DB-->>Views: Authentication Success
    Views-->>User: Establish Session & Redirect to Dashboard
    
    User->>Views: Click Dataset Loading
    Views->>CSV: Read CSV via Pandas
    Views-->>User: Render HTML Data Table
    
    User->>Views: Input Filter Age for Visualization
    Views->>CSV: Filter Data by Age & Generate Charts
    Views-->>User: Stream base64 Visual Plot to UI
    
    User->>Views: Enter Product Category for Suggestions
    Views->>CSV: Run CountVectorizer & Cosine Similarity on Categories
    Views-->>User: Display Recommended Product Categories Table
```

---

## 🧠 6. Machine Learning Pipeline

The recommendation system matches product categories through text similarity vector modeling:

```mermaid
graph TD
    CSV[(Dataset.csv)] -->|Extract Preferences| Categories[Product Categories]
    Categories -->|Tokenization| Vectorizer[Scikit-Learn CountVectorizer]
    Vectorizer -->|Vector Space Matrix| Vectors[Category Feature Vectors]
    Vectors -->|Similarity Matrices| Cosine[Cosine Similarity Metrics]
    Cosine -->|nlargest Mappings| Recommendations[Category Suggestion output]
```

1. **Category Vectorization**: Converts category names (e.g. `"Books"`, `"Electronics"`, `"Apparel"`) into token-frequency feature arrays:
   $$V(c) = [f_1, f_2, ..., f_n]$$
2. **Cosine Similarity Evaluation**: Computes the angular similarity metric between the user query vector $\mathbf{A}$ and the database vectors $\mathbf{B}$:
   $$\text{similarity} = \cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}$$
3. **Recommendations Display**: Lists the categories with the highest similarity values.

---

## 📂 7. Folder Structure

The project directory is structured as follows:

```text
├── ABSTRACT/                  # Short project summary
├── DOCUMENT/                  # Thesis reports / documentation
├── PPT/                       # Slides / Presentation
├── LICENSE                    # MIT Software License
├── README.md                  # Project overview and setup guides
├── requirements.txt           # Standardized Python dependencies
└── SOURCE CODE/               # Django application source code
    └── Customer Behaviour Analysis Using Data Mining Techniques with AI-Driven Recommendations/
        ├── manage.py          # Django CLI utility
        ├── db.sqlite3         # SQLite Database placeholder
        ├── DB.txt             # MySQL setup script
        ├── concept.txt        # Concept outline
        ├── Customer/          # Django project configurations (settings.py, urls.py)
        │   ├── settings.py
        │   ├── urls.py
        │   └── wsgi.py
        ├── CustomerApp/       # Django app source code (views.py, templates, static)
        │   ├── models.py
        │   ├── views.py
        │   ├── urls.py
        │   ├── templates/
        │   └── static/
        └── Dataset/           # Customer dataset
            └── Dataset.csv
```

---

## 🖼️ 8. Screenshots Section

### Home Page
`[screenshots/home.png]` *(Insert home.png screenshot here)*

### Login Screen
`[screenshots/login.png]` *(Insert login.png screenshot here)*

### Registration Screen
`[screenshots/register.png]` *(Insert register.png screenshot here)*

### Dashboard Portal
`[screenshots/dashboard.png]` *(Insert dashboard.png screenshot here)*

### Dataset Loading
`[screenshots/dataset.png]` *(Insert dataset.png screenshot here)*

### Customer Behaviour Visualization
`[screenshots/graphs.png]` *(Insert graphs.png screenshot here)*

### AI Recommendation Output
`[screenshots/recommendation.png]` *(Insert recommendation.png screenshot here)*

---

## 🛠️ 9. Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/customer-behaviour-analysis-ai.git
cd customer-behaviour-analysis-ai
```

### 2. Configure Virtual Environment
```bash
python3 -m venv .venv
source .venv/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Requirements
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure Database
Create a database named `behaviour` in your MySQL Server:
```sql
CREATE DATABASE behaviour;
```
*(Database user details can be updated inside `SOURCE CODE/.../Customer/settings.py`)*

### 5. Start the Application
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/index.html` in your browser.

---

## 📊 10. Features Table

| Module | Description |
| :--- | :--- |
| **Authentication** | Enables registration and logins, verifying credentials against the MySQL database. |
| **Dataset Loader** | Ingests `Dataset.csv` and renders customer logs as tables on the web portal. |
| **Data Analytics** | Filters user records by age thresholds, generating behavior charts. |
| **Visual Renderings** | Generates location demographics pie charts, purchase frequency lines, gender-based comparison bars, and spending distribution histograms. |
| **AI Suggestions** | Vectorizes category strings and utilizes Cosine Similarity to output recommended categories. |

---

## 💾 11. Dataset Description

The application processes **`Dataset.csv`** containing 1,000+ customer interaction records:

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `User_ID` | String | Unique customer identifier |
| `Age` | Integer | Customer age (used to filter analytics) |
| `Gender` | String | Customer gender (Male / Female) |
| `Location` | String | Demographics region (Urban / Suburban / Rural) |
| `Income` | Integer | Annual income parameters |
| `Interests` | String | User interests categories |
| `Last_Login_Days_Ago` | Integer | Recency metric indicating days since last access |
| `Purchase_Frequency` | Integer | Transaction volume counts |
| `Average_Order_Value` | Integer | Average spending amount per transaction |
| `Total_Spending` | Integer | Cumulative purchase amount |
| `Product_Category_Preference`| String | Queried category tag (used by recommendation model) |
| `Time_Spent_on_Site_Minutes`| Integer | Browsing engagement session metrics |
| `Pages_Viewed` | Integer | Total pages accessed during browsing |
| `Newsletter_Subscription` | Boolean | Subscription logs (TRUE / FALSE) |

---

## 🔮 12. Future Improvements
- **Django ORM Migrations**: Replace PyMySQL raw queries with native Django models.
- **Interactive JavaScript Charts**: Replace server-side Matplotlib PNG generation with dynamic client-side libraries (Chart.js or D3.js).
- **Decorated Route Protection**: Add login requirement decorators to prevent unauthenticated access to the data portals.
- **Enhanced Collaborative Filtering**: Integrate ratings matrices to recommend products based on user ratings instead of text similarity.

---

## 💡 13. Learning Outcomes
- **Web Architectures**: Practiced Django project setups, request routing, and template injections.
- **Security Engineering**: Patched SQL Injection vulnerabilities and handled database connection errors.
- **Vector Space Modeling**: Implemented Scikit-Learn `CountVectorizer` and computed cosine similarity metrics.
- **Visualization Pipelines**: Mastered Seaborn and Matplotlib subplots rendering and Base64 output streaming.

---

## ⚠️ 14. Challenges Faced
- **Thread Safety**: Generating Matplotlib charts concurrently can cause server crashes. Resolved by configuring Matplotlib to the non-interactive `Agg` backend.
- **Memory Mutations**: Finding recommendations mutated global dataset objects, corrupting visualization records. Solved by copying dataframes locally.
- **Circular Imports**: Resolved circular self-import dependencies that caused application startup warnings.

---

## 📝 15. Conclusion
This project demonstrates how web applications can integrate data mining techniques and machine learning algorithms. By resolving security flaws and concurrency issues, we transformed a basic prototype into a stable, secure, and production-ready web application.

---

## 👤 16. Author
- **Name**: *Your Name*
- **Email**: *your.email@example.com*
- **LinkedIn**: [linkedin.com/in/yourprofile](https://linkedin.com/)
- **GitHub**: [github.com/your-username](https://github.com/)

---

## 📄 17. License
This project is licensed under the MIT License. See [LICENSE](./LICENSE) for details.

---

## 🤝 18. Support
If this project helped you understand data mining integrations or Django web developments, please ⭐ this repository!
