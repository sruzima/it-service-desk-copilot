# IT Service Desk Copilot

An AI-powered application that uses Multilingual DistilBERT to automate IT support ticket classification, prioritize requests, and recommend appropriate support teams.

![Python](https://img.shields.io/badge/Python-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-orange)
![Hugging Face](https://img.shields.io/badge/HuggingFace-yellow)
![Streamlit](https://img.shields.io/badge/Streamlit-red)

## Live Demo

**[Launch IT Service Desk Copilot](https://it-service-desk-copilot.streamlit.app/)**

Try the application directly without installing anything.

## Project Overview

This project explores how AI can reduce manual ticket triage, improve operational efficiency, and assist IT support engineers in their daily activities.

The application uses a fine-tuned Multilingual DistilBERT transformer model to classify support tickets into four categories:

- IT Support
- Product Support
- Service Outages and Maintenance
- Technical Support

### Key Features

- Automated ticket classification.
- Multilingual text processing.
- Prediction confidence scoring.
- Priority and routing recommendations.
- Manual review for predictions below 60% confidence.
- Interactive Gradio and Streamlit interfaces.

## System Architecture

![System Architecture](images/architecture.png)

The system processes support tickets through tokenization, transformer-based classification, and business rules before displaying recommended actions.

## Dataset and Model Performance

The model was fine-tuned using the [Multilingual Customer Support Tickets dataset](https://www.kaggle.com/datasets/tobiasbueck/multilingual-customer-support-tickets) from Kaggle.

| Metric | Result |
|---|---:|
| Processed tickets | 5,648 |
| Test accuracy | 51.50% |
| Majority-class baseline | 26.55% |
| Macro F1 | 0.5327 |

The project demonstrates the feasibility of AI-assisted ticket classification. However, overlapping categories, dataset limitations, and overfitting remain areas for improvement.

## Technologies Used

Python, PyTorch, Multilingual DistilBERT, Hugging Face, Scikit-learn, Pandas, Google Colab, Gradio, Streamlit, and GitHub.

## Getting Started

### Run using Google Colab

1. Download the notebook from this repository.
2. Upload it to [Google Colab](https://colab.research.google.com/).
3. Enable a GPU runtime.
4. Follow the dataset and dependency instructions in the notebook.
5. Execute the cells sequentially.

### Run Locally

Clone the repository using its GitHub URL and create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the environment and install the required dependencies. The following is a suggested starting environment:

```bash
pip install torch transformers datasets accelerate
pip install pandas numpy scikit-learn
pip install matplotlib seaborn jupyter gradio streamlit
```

Launch the notebook:

```bash
jupyter notebook
```

Open the project notebook and follow the instructions.

### Run the Streamlit Application

If you have the application source code, dependencies, and fine-tuned model configured:

```bash
streamlit run app.py
```

Access the application at `http://localhost:8501`.

## Future Improvements

The long-term vision is to transform this prototype into a secure, enterprise-ready IT Service Desk Assistant.

- **Model improvement:** Better training data, classification accuracy, and confidence calibration.
- **RAG integration:** Retrieve knowledge base articles and generate grounded troubleshooting recommendations.
- **ITSM integration:** Connect with ServiceNow, Jira Service Management, and other support platforms.
- **AI security:** Implement prompt injection protection, sensitive data redaction, guardrails, and access controls.
- **AI infrastructure:** Containerization, Kubernetes, CI/CD, dedicated inference APIs, and monitoring.
- **Intelligent incident management:** Incident correlation, root cause investigation assistance, and human-approved remediation.

## Responsible AI

This application is an educational and research prototype, not a production-ready autonomous support system. Human oversight remains essential. Do not submit confidential or sensitive information to the public application.

## Author

**Solomon Ruzima**

Master of Professional Studies in Applied Artificial Intelligence — Northeastern University, Roux Institute.

Combining IT infrastructure, platform engineering, cybersecurity, and artificial intelligence to build secure and intelligent solutions.

- [GitHub](https://github.com/sruzima)
- [LinkedIn](https://www.linkedin.com/in/solomon-ruzima/)

---

**Project Status:** Working prototype | Continuous development
