# 💰 AI Student Finance Analyser

A Google Colab notebook that reads your expense data, visualises your spending with interactive charts, and uses **Google Gemini AI** to give you personalised saving tips — all in one cell.

---

## 🚀 Quick Start

### 1. Get a Gemini API Key
1. Go to [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
2. Click **Create API Key** → copy it
3. In Google Colab, open the **🔑 Secrets** tab (left sidebar)
4. Add a secret named exactly: `GOOGLE_API_KEY` and paste your key

### 2. Prepare Your Data
Your file needs at least these two columns (names are flexible, just capitalise them):

| Category | Amount |
|----------|--------|
| Food     | 350    |
| Transport| 120    |
| Netflix  | 45     |

Supported formats: `.xlsx` or `.csv`

### 3. Run the Notebook
Run the single cell — it will:
- Prompt you to upload your file
- Display a **pie chart** (spending breakdown) + **bar chart** (by category)
- Print **AI-generated financial advice** from Gemini

---

## 📦 Requirements

All installed automatically via `pip`:

```
google-genai
pandas
plotly
openpyxl
```

---

## 🤖 What the AI Returns

Given your top 3 spending categories, Gemini provides:

1. **Biggest spending issue** — what stands out
2. **3 saving tips** — practical advice for students
3. **Financial health score** — rated out of 10

---

## ⚠️ Common Issues

| Error | Fix |
|-------|-----|
| `429 RESOURCE_EXHAUSTED` | Free tier quota used up. Wait, or create a new API key on a fresh Google project |
| `KeyError: 'Category'` | Check your column names — they must be `Category` and `Amount` (capitalised) |
| Charts show but no AI tips | Quota exhausted mid-run — the retry logic will wait 15s and try again (3 attempts) |
| `❌ Quota exhausted` message | Create a new API key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey) |

---

## 💡 Tips for Students

- Use `gemini-2.0-flash-lite` (already set) — it has the most generous free quota
- Keep your expense file small (under 50 rows) to save tokens
- If you hit limits, create a new Google Cloud project for a fresh free quota

---

## 📁 Project Structure

```
├── finance_analyser.ipynb   # Main Colab notebook
└── README.md                # This file
```

---

## 🛠 Built With

- [Google Gemini API](https://ai.google.dev/) — AI financial advice
- [Plotly](https://plotly.com/python/) — Interactive charts
- [Pandas](https://pandas.pydata.org/) — Data processing
- [Google Colab](https://colab.research.google.com/) — Runtime environment

---

## 📄 License

MIT — free to use and modify for learning purposes.
