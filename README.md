# 📊 Data Analysis — Kenya Tech Sales

A Python data analysis project that explores a sales dataset using **Pandas**, **Matplotlib**, and **Seaborn**. Generates summary statistics and visual charts.

Built by **Kimani Mukundi** as part of a personal data & AI portfolio.

---

## 📌 What It Analyses

A dataset of 500 tech product sales records across Kenya, covering:
- Products (Laptops, Phones, Tablets, etc.)
- Regions (Nairobi, Mombasa, Kisumu, Nakuru, Eldoret)
- Sales revenue, quantity, ratings, and dates

---

## 📈 Charts Generated

| Chart | Description |
|-------|-------------|
| `sales_by_product.png` | Bar chart of total revenue per product |
| `sales_by_region.png` | Pie chart of regional sales share |
| `monthly_trend.png` | Line chart of monthly sales over the year |
| `rating_distribution.png` | Histogram of customer ratings |

---

## 🛠️ Tech Stack

- **Python 3**
- **Pandas** — data loading, cleaning, aggregation
- **Matplotlib** — chart generation
- **Seaborn** — chart styling

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/kyatrixxkush/data-analysis.git
cd data-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate the dataset
```bash
python generate_data.py
```

### 4. Run the analysis
```bash
python analysis.py
```

### 5. View results
Check the `output/` folder for charts and the summary report.

---

## 📁 Project Structure

```
data-analysis/
├── generate_data.py   # Generates the sample dataset
├── analysis.py        # Main analysis script
├── requirements.txt   # Dependencies
├── data/              # Dataset folder (auto-created)
│   └── sales_data.csv
├── output/            # Results folder (auto-created)
│   ├── sales_by_product.png
│   ├── sales_by_region.png
│   ├── monthly_trend.png
│   ├── rating_distribution.png
│   └── report.txt
└── README.md
```

---

## 💡 Key Concepts Demonstrated

- Loading and exploring CSV data with Pandas
- Data aggregation and grouping
- Descriptive statistics
- Data visualisation with Matplotlib & Seaborn
- Generating summary reports programmatically
