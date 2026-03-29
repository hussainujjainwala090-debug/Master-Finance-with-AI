# ============================================================
# 💰 AI Student Finance Analyser
# ============================================================

!pip install -q google-genai pandas plotly openpyxl

import pandas as pd, plotly.graph_objects as go, io, time
from plotly.subplots import make_subplots
from google.genai import Client
from google.colab import userdata, files

# --- Connect ---
client = Client(api_key=userdata.get('GOOGLE_API_KEY'))
print("✅ Gemini connected!")

# --- Upload Data ---
uploaded = files.upload()
filename = list(uploaded.keys())[0]
df = pd.read_excel(io.BytesIO(uploaded[filename])) if filename.endswith('.xlsx') \
     else pd.read_csv(io.BytesIO(uploaded[filename]))
df.columns = [c.strip().capitalize() for c in df.columns]


summary = df.groupby('Category')['Amount'].sum().sort_values(ascending=False).reset_index()
total   = df['Amount'].sum()


fig = make_subplots(rows=1, cols=2, specs=[[{"type":"pie"},{"type":"bar"}]],
                    subplot_titles=("Breakdown", "By Category"))
fig.add_trace(go.Pie(labels=summary['Category'], values=summary['Amount'], hole=0.4), row=1, col=1)
fig.add_trace(go.Bar(x=summary['Category'], y=summary['Amount'], marker_color='#4f8ef7'), row=1, col=2)
fig.update_layout(title=f"Monthly Spend | Total: AED {total:.2f}", template='plotly_dark',
                  height=420, showlegend=False)
fig.show()

top3 = summary.head(3).to_string(index=False)  # ✅ only send top 3 rows, not full data

prompt = f"Student spent AED {total:.0f}. Top categories: {top3}. Give: 1) biggest issue 2) 3 saving tips 3) health score /10. Be brief."

def ask_gemini(prompt):
    for attempt in range(3):
        try:
            return client.models.generate_content(model="gemini-2.0-flash-lite", contents=prompt).text
        except Exception as e:
            if "429" in str(e): time.sleep((attempt+1)*15)
            else: raise
    return "❌ Quota exhausted — try again later or use a new API key."

print("\n🤖 AI Financial Advice\n" + "="*40)
print(ask_gemini(prompt))