Hybrid AI Fake News Detector

The Hybrid AI Fake News Detector is an intelligent system designed to analyze news content and determine its credibility using a combination of Natural Language Processing (NLP), web scraping, algorithmic verification, and Large Language Model (LLM) reasoning. The main objective of this project is to reduce AI hallucinations by combining traditional verification methods with real-world evidence sources before generating conclusions.

Unlike conventional fake news detection systems that rely purely on machine learning models or static datasets, this project introduces a hybrid architecture where multiple verification layers work together. The system can accept either plain news text or a webpage URL as input. If a URL is provided, the application extracts readable content from the webpage and then processes it through several analytical stages to determine how trustworthy the information is.

The final output includes a credibility score, extracted factual claims, external evidence links, and an AI-generated explanation of the reasoning behind the decision. This makes the system more transparent and interpretable compared to standalone AI models.

Features

Accepts both news text and article URLs as input
Automatically extracts readable content from web pages
Identifies factual claims using NLP techniques
Searches external sources for verification evidence
Compares claims with real-world information using similarity methods
Generates a credibility score based on multiple signals
Uses LLM reasoning (Groq API) for explanation and analysis
Interactive user interface built with Streamlit


System Architecture

The system follows a modular pipeline architecture to improve reliability and scalability.

Workflow:

Input → Scraper → Source Credibility Check → Claim Extraction → Evidence Search → Similarity Verification → LLM Analysis → Final Scoring → UI

This hybrid approach improves robustness by incorporating external verification before AI reasoning, reducing hallucination risks.



Tech Stack

- Python
- Streamlit (User Interface)
- BeautifulSoup (Web Scraping)
- Requests (HTTP Handling)
- NLTK (Natural Language Processing)
- Sentence Similarity / Embeddings
- Groq LLM API
- Environment Variables (.env) for API Security

---

Installation and Setup

Follow these steps to run the project locally:

Clone Repository

```bash
git clone https://github.com/aarx09/fake-news-detector.git
cd fake-news-detector
```

Create Virtual Environment (Optional but Recommended)
```
python -m venv .venv
```
Activate environment:
```Windows
.venv\Scripts\activate
```
```Mac / Linux
source .venv/bin/activate
```
```Install Dependencies
pip install -r requirements.txt
```
Add API Key
Create a .env file in the project folder(modify if present):
GROQ_API_KEY=your_api_key_here
```Run Application
streamlit run app.py
```
The app will open in your browser at:
```
http://localhost:8501
```


To terminate use “ctrl+c”
In the vs code terminal
