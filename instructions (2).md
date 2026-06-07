# Instructions to Run the Project

---

## Option A — Run Locally (Recommended)

### Step 1 — Check Python Version
```bash
python --version
# Should be 3.7 or higher
```

### Step 2 — Install Dependencies
```bash
pip install streamlit pandas plotly
```

> Using a virtual environment (recommended):
> ```bash
> python -m venv venv
> source venv/bin/activate        # Windows: venv\Scripts\activate
> pip install streamlit pandas plotly
> ```

### Step 3 — Run the App
```bash
streamlit run app.py
```

### Step 4 — Open in Browser
Streamlit will print:
```
Local URL:  http://localhost:8501
```
Open that URL. You'll see the upload screen.

### Step 5 — Upload a CSV
Click **Browse files** or drag and drop any CSV.  
The dashboard populates automatically — no further setup needed.

---

## Option B — Run on Google Colab

### Step 1 — Install packages
```python
!pip install -q streamlit plotly pyngrok pandas
```

### Step 2 — Write app.py
Copy the full contents of `app.py` into a cell and run:
```python
%%writefile app.py
# paste app.py contents here
```

### Step 3 — Start Streamlit
```python
import os
os.system("streamlit run app.py --server.port 8501 &")

import time
time.sleep(10)
```

### Step 4 — Expose with ngrok
Get a free token from [ngrok.com](https://dashboard.ngrok.com/signup), then:
```python
from pyngrok import ngrok
ngrok.set_auth_token("YOUR_NGROK_TOKEN")   # replace with your token
tunnel = ngrok.connect(addr=8501)
print(tunnel.public_url)
```
Click the printed URL to open the live dashboard.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Run `pip install streamlit pandas plotly` |
| Port 8501 already in use | Run `pkill -f streamlit` then retry |
| Charts not showing | Make sure your CSV has numeric columns |
| Bar chart not showing | Make sure your CSV has at least one text/categorical column |
| Colab: blank page | Wait 10–15 seconds after starting Streamlit before connecting ngrok |
| Colab: ngrok error | Ensure your ngrok auth token is valid at dashboard.ngrok.com |
