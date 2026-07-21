# ai_internship_portfolio
# 35-Day / 120-Hour AI Internship Curriculum — BCA Students

**Audience:** Intermediate-level BCA interns (comfortable with basic programming & databases)
**Format:** 35 sessions, ~3.5 hrs/day average = **120 hours**, across 5 weekly phases
**Session structure:** each day pairs a short concept walkthrough (~1–1.5 hrs) with a hands-on lab (~2–2.5 hrs) — theory is always in service of something the student builds that day.

**Design principles:**
- **Portfolio-first** — GitHub is touched from Day 1, not bolted on in the last week.
- **GenAI is core, not a bonus module** — LLM APIs, prompt engineering, RAG, and vector databases are now baseline expectations for junior AI roles, so they get a full week, not an afterthought.
- **Free-tier only** — every tool (Colab, Kaggle, Hugging Face Spaces) is free, so cost is never a barrier for a student cohort.
- **Honest about scope** — agentic AI (multi-agent systems) gets one grounded touchpoint, not a rushed "mastery" module, because that depth genuinely takes months on its own.

## Program Structure at a Glance

| Week | Days | Phase | Focus |
|---|---|---|---|
| 1 | 1–7 | Foundations | Python, math & data-handling refresh; GitHub setup |
| 2 | 8–14 | Core Machine Learning | Regression, classification, evaluation, clustering → **Mini-Project 1** |
| 3 | 15–21 | Advanced ML & Deep Learning | Ensembles, neural nets, CNNs, transfer learning → **Mini-Project 2** |
| 4 | 22–28 | NLP, GenAI & Deployment | Classical NLP, LLM APIs, RAG, agents intro, Flask/Streamlit → **Mini-Project 3** |
| 5 | 29–35 | Capstone & Career Launch | End-to-end capstone build, resume, GitHub polish, mock interviews |

## Tech Stack & Tools Covered

- **Language & environment:** Python 3.x, Jupyter/Google Colab, VS Code
- **Version control & portfolio:** Git & GitHub (used from Day 1)
- **Data handling:** NumPy, Pandas (with a brief SQL → `pandas.read_sql` bridge on Day 4, since students already know databases)
- **Visualization:** Matplotlib, Seaborn
- **Classical ML:** scikit-learn, XGBoost/LightGBM
- **Deep learning:** TensorFlow/Keras (PyTorch is a straightforward swap — see Notes)
- **NLP & GenAI:** NLTK/spaCy for classical NLP; Hugging Face Transformers for pretrained models; an LLM API (Claude/GPT-class) for prompt engineering; a lightweight intro to LangChain-style chaining and tool use
- **Vector search:** FAISS or ChromaDB (free-tier friendly)
- **Deployment:** Flask/FastAPI for APIs, Streamlit/Gradio for demos, Hugging Face Spaces for free hosting
- **Datasets & practice:** Kaggle, UCI ML Repository
- **Career tools:** resume templates, LinkedIn/GitHub profile optimization, mock interviews

---

## Week 1 (Days 1–7): Foundations — Python, Math & Data Handling Refresh
*Goal: rebuild fluency in Python and the math ML depends on, get comfortable in NumPy/Pandas, and start a professional GitHub presence on day one.*

| Day | Topic/Concept | Practical Task/Assignment | Hours |
|---|---|---|---|
| 1 | AI/ML landscape overview; environment setup (Python, Colab/Jupyter, VS Code); Git & GitHub basics | Install the toolchain; create an `ai-internship-portfolio` GitHub repo; first commit with a starter README | 3.5 |
| 2 | Python refresher for data work: functions, comprehensions, OOP basics, file I/O, JSON/CSV handling | Solve 10 applied Python problems that mimic real data-wrangling tasks; push solutions to GitHub | 3.5 |
| 3 | NumPy deep dive: arrays, broadcasting, vectorization, core linear algebra operations | Implement linear regression **from scratch** using only NumPy — no ML library | 3.5 |
| 4 | Pandas for data wrangling: DataFrames, filtering, groupby, merging, missing/duplicate data | Clean and explore a messy real-world dataset; optionally pull part of it via `pandas.read_sql` | 3.5 |
| 5 | Data visualization (Matplotlib, Seaborn) and exploratory data analysis (EDA) principles | Produce a 5+ chart EDA notebook on Day 4's dataset with written insights | 3.5 |
| 6 | Essential math for ML: vectors/matrices/dot products, gradient intuition, probability & statistics basics | Math problem set + a notebook visualizing gradient descent on a simple cost function | 3.5 |
| 7 | Week 1 review; professional Git/GitHub practices (README structure, `.gitignore`, `requirements.txt`); "explaining your code" soft-skills session | Refactor the Week 1 repo into a clean, recruiter-ready structure; short quiz | 3.0 |

**Week 1 total: 24 hours**

## Week 2 (Days 8–14): Core Machine Learning
*Goal: go from "I can call `.fit()`" to understanding what's actually happening — regression, classification, proper evaluation, and unsupervised learning — culminating in Mini-Project 1.*

| Day | Topic/Concept | Practical Task/Assignment | Hours |
|---|---|---|---|
| 8 | Intro to ML: supervised vs. unsupervised vs. reinforcement learning; the scikit-learn workflow | Build a first end-to-end scikit-learn pipeline on a classic dataset (Iris/Wine) | 3.5 |
| 9 | Regression algorithms: Linear, Polynomial, Ridge & Lasso | Predict a continuous target (e.g., house prices); compare models with MAE, RMSE, R² | 3.5 |
| 10 | Classification I: Logistic Regression, K-Nearest Neighbours, Decision Trees | Build a classifier for a business scenario (e.g., customer churn or loan approval) | 3.5 |
| 11 | Model evaluation & validation: train/test split, k-fold CV, confusion matrix, precision/recall/F1, ROC-AUC | Rigorously evaluate Day 10's model; tune the decision threshold; write a 1-page evaluation summary | 3.5 |
| 12 | Feature engineering & preprocessing: encoding, scaling, class imbalance, feature selection | Apply advanced preprocessing to Day 10's model; document the performance gain | 3.5 |
| 13 | Unsupervised learning: K-Means & hierarchical clustering, PCA for dimensionality reduction | Customer/market segmentation project on a retail dataset; visualize clusters via PCA | 3.5 |
| 14 | **Mini-Project 1 build day** + Week 2 review | Finalize, document, and push Mini-Project 1 to GitHub (EDA, model, README, results); 5-minute peer demo | 3.0 |

**Week 2 total: 24 hours**

## Week 3 (Days 15–21): Advanced ML & Deep Learning Foundations
*Goal: move from single models to ensembles, then cross into deep learning — building real intuition for neural nets before reaching for a framework, then applying CNNs to images. Culminates in Mini-Project 2.*

| Day | Topic/Concept | Practical Task/Assignment | Hours |
|---|---|---|---|
| 15 | Ensemble learning I: Bagging & Random Forests | Improve Day 9/10 models with Random Forest; compare against the single-tree baseline | 3.5 |
| 16 | Ensemble learning II: Gradient Boosting, XGBoost/LightGBM | Class mini-leaderboard: best-scoring boosted model on a shared dataset | 3.5 |
| 17 | Neural network foundations: perceptrons, activation functions, forward/backpropagation intuition | Build a tiny neural net from scratch in NumPy to solve the XOR problem | 3.5 |
| 18 | Deep learning with TensorFlow/Keras: building and training your first ANN | Train a feedforward neural net on a tabular dataset | 3.5 |
| 19 | Convolutional Neural Networks: convolutions, pooling, filters | Build and train a CNN on MNIST/Fashion-MNIST; visualize learned filters | 3.5 |
| 20 | Transfer learning with pretrained CNNs (MobileNet/ResNet) | Fine-tune a pretrained model on a custom image dataset | 3.5 |
| 21 | **Mini-Project 2 build day** + Week 3 review | Finalize, document, and push Mini-Project 2 (CV project) to GitHub; peer demo | 3.0 |

**Week 3 total: 24 hours**

## Week 4 (Days 22–28): NLP, Generative AI & Deployment
*Goal: cover classical NLP, then move into the modern GenAI stack (LLM APIs, prompt engineering, RAG, a first taste of agents) that's now a baseline expectation for junior AI roles — and learn to actually ship a model as a working demo. Culminates in Mini-Project 3.*

| Day | Topic/Concept | Practical Task/Assignment | Hours |
|---|---|---|---|
| 22 | NLP fundamentals: text cleaning, tokenization, stemming/lemmatization, Bag-of-Words, TF-IDF | Build a spam or sentiment classifier using classical NLP + scikit-learn | 3.5 |
| 23 | Word embeddings & the transformer shift: Word2Vec intuition, attention mechanism overview, what LLMs are | Use pretrained embeddings for a text-similarity task; summarize one landmark NLP idea in your own words | 3.5 |
| 24 | Working with LLM APIs & prompt engineering fundamentals; chaining calls (LangChain-style) | Build a small app powered by an LLM API (e.g., a study-notes summarizer or resume reviewer) | 3.5 |
| 25 | Retrieval-Augmented Generation (RAG) & vector databases; a first, honest look at AI agents and tool-calling as the step beyond RAG | Build a simple RAG pipeline over your own PDFs/notes; extend it with **one** tool-call (e.g., a calculator function) to see how an agent differs from plain RAG | 3.5 |
| 26 | Model deployment I: REST APIs with Flask/FastAPI | Wrap a Mini-Project model in a working REST API with documented endpoints | 3.5 |
| 27 | Model deployment II: interactive demos with Streamlit/Gradio; free-tier cloud hosting | Deploy a model as a live web app with a shareable public link | 3.5 |
| 28 | **Mini-Project 3 build day** + Week 4 review | Finalize, document, and push Mini-Project 3 (LLM-powered app) with a live demo link | 3.0 |

**Week 4 total: 24 hours**

## Week 5 (Days 29–35): Capstone Project & Career Launch
*Goal: bring everything together in one end-to-end system the student owns fully, then turn the whole 35 days into a resume, a GitHub portfolio, and interview-ready talking points.*

| Day | Topic/Concept | Practical Task/Assignment | Hours |
|---|---|---|---|
| 29 | Capstone kickoff: problem selection, scoping, dataset sourcing | Submit a 1-page proposal: problem statement, dataset, approach, success metric | 3.5 |
| 30 | Capstone: data collection, cleaning & EDA | Complete a full EDA notebook for the capstone dataset | 3.5 |
| 31 | Capstone: baseline model building & iteration | Build and compare at least two modeling approaches; log experiment results | 3.5 |
| 32 | Capstone: evaluation, tuning & explainability (feature importance/SHAP) | Finalize the best model and add an interpretability analysis | 3.5 |
| 33 | Capstone: deployment & documentation | Deploy the capstone as a live app; write a full project README/report | 3.5 |
| 34 | Career readiness: resume building, LinkedIn optimization, GitHub profile README, portfolio site (optional) | Produce a finalized AI/ML-focused resume and a polished GitHub profile page | 3.5 |
| 35 | Final capstone presentations, mock technical interviews, program wrap-up | Present the capstone to a panel/peers; complete one mock interview with feedback | 3.0 |

**Week 5 total: 24 hours**

### **Program total: 120 hours ✅**

---

## Mini-Projects

### Mini-Project 1 — Credit Risk / Loan Default Predictor *(due Day 14 · classical ML)*
Use a public lending dataset to predict default risk end-to-end: EDA → feature engineering → comparing 3+ models → a business-framed evaluation (e.g., cost of a false negative vs. a false positive). Stands out in interviews because it shows the candidate reasoning about *why* a metric was chosen, not just chasing accuracy.

### Mini-Project 2 — Real-World Image Classifier via Transfer Learning *(due Day 21 · deep learning/CV)*
Pick a socially useful, India-relevant problem — currency note recognition, plant-leaf disease detection, or waste segregation (recyclable vs. non-recyclable) — fine-tune a pretrained CNN, and wrap it in a simple UI. Stands out because transfer learning is an industry-default technique, and the result is instantly demoable.

### Mini-Project 3 — Document Q&A Assistant or Resume–Job Matcher *(due Day 28 · NLP/GenAI)*
Either a RAG chatbot that answers questions from a set of PDFs (lecture notes, a textbook chapter), or an LLM-powered tool that scores/improves a resume against a job description. RAG + LLM-API integration is currently one of the highest-demand, highest-premium skills for junior AI roles, and it's the easiest of the three to demo live in an interview.

## Major Capstone Project (Week 5)

Have students pick one, or assign in small groups of 3–4 to keep variety across the cohort:

1. **AI Career & Course Recommendation Engine** — matches a student's structured profile (skills, interests, marks) against course/job data using NLP-based similarity. Shows recommender-system thinking and full-stack ownership.
2. **Smart Attendance System with Analytics Dashboard** — face-detection-based attendance capture feeding a dashboard with trend analytics. Combines CV + data engineering + visualization, and is instantly relatable to any interviewer.
3. **Multilingual RAG Customer-Support Chatbot** — a chatbot for a mock Indian business (e-commerce/services) answering FAQs and order queries from a knowledge base, ideally with Hindi/Odia support. Demonstrates the current highest-value GenAI stack (RAG + vector DB + LLM + deployment); ambitious students can extend it with one agentic step (e.g., a live order-status lookup tool call).
4. **Agricultural Price/Yield Prediction Tool** — regression/time-series forecasting for crop yield or mandi prices using public agricultural datasets. Strong classical-ML depth with clear real-world, socio-economic relevance.

## Career-Readiness Integration

Resume and portfolio milestones are built into the program, not bolted on at the end:
- **Day 1:** GitHub portfolio repo created
- **Day 7:** Repo restructured to a recruiter-ready standard (README, `.gitignore`, `requirements.txt`)
- **Days 14, 21, 28:** Each mini-project pushed with a full README + live demo/results, plus a 5-minute peer presentation (interview-pitch practice)
- **Day 34:** Full AI/ML-focused resume, LinkedIn, and GitHub profile README
- **Day 35:** Capstone presented to a panel, followed by a mock technical interview with feedback

**Resume-bullet formula to teach explicitly on Day 34:** Action + Technique + Measurable Result.
- *"Built a loan-default classifier (XGBoost, scikit-learn) achieving 89% recall while cutting false positives by 15% vs. a logistic-regression baseline."*
- *"Built and deployed a RAG-based document Q&A assistant (vector DB, LLM API, Streamlit) answering questions over 50+ pages of unstructured notes."*

Keywords worth surfacing explicitly on the resume/GitHub profile: RAG pipelines, vector databases, LLM APIs, model deployment — these are consistently the highest-signal terms in current junior AI hiring.

## Notes & Customization

- **Framework swap:** TensorFlow/Keras can be swapped for PyTorch without changing the sequencing — only Days 17–20 and 26 reference the framework directly.
- **Compute-light option:** if GPU access is limited, keep Week 3's CNN work on small subsets (Fashion-MNIST/CIFAR-10) so training finishes comfortably within free-tier Colab sessions.
- **Agentic AI as a "Week 6":** multi-agent orchestration (LangGraph, CrewAI, MCP) is currently the fastest-growing AI skill category, but genuine depth takes months, not a day — Day 25 gives an honest first taste; a follow-on module is a strong option for advanced cohorts or a second internship cycle.
- **Refresh datasets yearly:** the mini-project/capstone domains above are starting suggestions — swapping in local or institution-relevant datasets keeps the program feeling current for each new cohort.
