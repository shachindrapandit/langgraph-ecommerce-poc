# Ecommerce AI POC using LangGraph

## Overview

This project is a **multimodal AI Proof of Concept (POC)** for ecommerce product analysis.
It takes **product image + text description** as input and outputs **structured product data** in CSV format.

---

##  Problem Statement

Ecommerce platforms often have:

* Incomplete product data
* Unstructured descriptions
* Missing attributes

### Goal:

Automatically extract:

* Color
* Size
* Attributes
* GST
* Confidence score

 And route low-confidence cases for **human review**

---

##  Solution Approach

We use a **LangGraph-based workflow** to:

1. Extract product details using AI (Vision + Text)
2. Validate and score the output
3. Decide:

   * Save to CSV (if confident)
   * Send for human review (if uncertain)

---

##  Architecture

```
UI (Streamlit)
      ↓
FastAPI (API Layer)
      ↓
LangGraph Workflow
      ↓
[Extract → Validate → Decide]
        ↓           ↓
    CSV Output   Human Review
```

---

##  Workflow (LangGraph)

### 1. Extract Node

* Uses multimodal LLM
* Extracts structured product data

### 2. Validate Node

* Applies rule-based scoring
* Identifies missing fields

### 3. Decision Node

* If confidence < 80 → Human Review
* Else → Save to CSV

### 4. Output Node

* Writes result to CSV OR logs for review

---

##  Project Structure

```
ecommerce-ai-poc/
│
├── app/
│   ├── main.py        # Entry point for workflow
│   ├── api.py         # FastAPI endpoints
│
├── graph/
│   └── workflow.py    # LangGraph orchestration
│
├── nodes/
│   ├── extract.py     # LLM extraction logic
│   ├── validate.py    # Validation + scoring
│   ├── decide.py      # Routing logic
│   ├── output.py      # CSV / review handling
│
├── services/
│   └── llm_service.py # OpenAI API wrapper
│
├── models/
│   └── schema.py      # Data schema (Pydantic)
│
├── utils/
│   ├── scoring.py     # Confidence scoring
│   └── csv_writer.py  # CSV generation
│
├── ui/
│   └── app.py         # Streamlit UI
│
├── data/
│   └── output.csv     # Output file
│
├── requirements.txt
└── README.md
```

---

##  Libraries Used

| Library   | Purpose                |
| --------- | ---------------------- |
| langgraph | Workflow orchestration |
| openai    | Multimodal AI model    |
| fastapi   | Backend API            |
| uvicorn   | ASGI server            |
| streamlit | UI                     |
| pandas    | CSV handling           |
| pydantic  | Data validation        |

---

##  Installation

### 1. Create virtual environment

```bash
python3 -m venv myenv
source myenv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

##  Environment Setup

Set OpenAI API key:

```bash
export OPENAI_API_KEY=your_api_key
```

---

##  Execution Steps

### 1. Run FastAPI backend

```bash
python3 -m uvicorn app.api:app --reload
```

### 2. Run Streamlit UI

```bash
python3 -m streamlit run ui/app.py
```

### 3. Open UI

```
http://localhost:8501
```

---

##  How to Test

1. Upload product image
2. Enter description:

```
Men blue cotton t-shirt size M
```

3. Click **Analyze**

---

##  Output

### JSON Response

```json
{
  "color": "blue",
  "size": "M",
  "attributes": ["cotton"],
  "gst": 5,
  "confidence_score": 85,
  "missing_fields": []
}
```

### CSV File

```
data/output.csv
```

---

##  Key Features

* Multimodal AI (image + text)
* LangGraph workflow orchestration
* Confidence-based decision system
* Human-in-the-loop fallback
* Modular architecture

---

##  Design Decisions

### Why LangGraph?

* Supports **stateful workflows**
* Enables **conditional routing**
* Clean separation of nodes

### Why FastAPI?

* Lightweight and fast
* Easy integration with UI

### Why Streamlit?

* Quick UI for demos
* Minimal frontend effort

---

##  Known Limitations

* Depends on LLM accuracy
* GST estimation is heuristic
* Requires API credits
* No persistent database (POC only)

---

##  Future Improvements

* Add database (PostgreSQL)
* Add async batch processing
* Improve GST logic with rules
* Add product category classification
* Deploy on cloud (AWS/GCP)