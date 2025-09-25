AI-Powered Social Support Application Workflow

This project is a proof-of-concept AI workflow designed for a government social security department to automate the assessment and approval of financial and economic support applications. The primary goal is to drastically reduce the application processing time from the current 5 to 20 working days down to a few minutes, leveraging a GenAI Chatbot for live interactions.


The system addresses key pain points of the manual process, including manual data gathering from scanned and handwritten documents, inconsistent information across sources, time-consuming reviews, and subjective, bias-prone decision-making.

Architecture
The solution is built on a multi-layered, service-oriented architecture:

Frontend: A user-friendly web interface built with Streamlit provides an interactive chat-like experience for applicants to submit their documents.

Backend API: A robust API built with FastAPI serves as the central orchestrator, managing requests from the frontend and coordinating the AI workflow.

AI and Data Core: This layer consists of several components:

Document Processor: Handles multimodal data ingestion (PDFs, images, text) to extract raw content.

LLM Service: Connects to a locally hosted LLM via Ollama to perform structured data extraction and generate final recommendations.

ML Service: Uses a trained Scikit-learn model to perform an objective eligibility assessment based on extracted data.

Database: A PostgreSQL database, managed via Docker, provides persistent storage for all application data.

Features: Interactive Application Submission: A clean web UI for uploading multiple documents simultaneously.

Multimodal Data Processing: Capable of ingesting and extracting text from PDFs, images (using OCR), and plain text files.

AI-Powered Data Extraction: Leverages a local Large Language Model (LLM) to parse unstructured text and extract key information into a structured format.

Automated Eligibility Assessment: A Scikit-learn classification model provides an immediate, data-driven eligibility prediction.

Dynamic Recommendation Generation: The LLM generates a final, human-readable summary with recommendations for both financial and economic enablement support based on the assessment outcome.

Persistent Storage: All submitted application data and results are saved to a PostgreSQL database.

Technology Stack
Category	Technology
Programming Language	
Python 3.10+ 

Backend Framework	
FastAPI 

Frontend Framework	
Streamlit 

Database	
PostgreSQL (via Docker) 

AI / Machine Learning	
Scikit-learn, Pandas 

GenAI / LLM	
Ollama (hosting a model like Llama 3) 

Document Processing	PyMuPDF (for PDFs), Pytesseract (for OCR)
Containerization	Docker, Docker Compose

Export to Sheets
Prerequisites
Before you begin, ensure you have the following installed on your system:

Git
Python 3.10 or higher
Docker and Docker Compose
Ollama: Download and install from the official Ollama website.
Tesseract-OCR Engine: The pytesseract library is a wrapper. You must install the engine itself.

Setup and Installation
Follow these steps to set up the project locally.

1. Clone the Repository
Bash
git clone <your-repository-url>
cd social_support_automation

2. Create and Activate Virtual Environment
Bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
Bash
pip install -r requirements.txt
4. Configure Environment Variables
Create a .env file in the project root by copying the example file. The default values are configured to work with the docker-compose.yml file.

Bash
cp .env.example .env

5. Set Up External Services
A. Start the PostgreSQL Database
Ensure Docker is running, then start the database service in detached mode:
Bash
docker-compose up -d

B. Download and Run the Local LLM
Open a new terminal and run the following command. The first run will download the model, which may take some time.

Bash
ollama run llama3:8b
Leave this terminal running in the background.

6. Train the Machine Learning Model
Run the training script to create the eligibility classifier model file.

Bash
python ml_models/training/train_model.py
Running the Application
You will need to run the backend and frontend in two separate terminals. Ensure your virtual environment is activated in both.

Terminal 1: Start the FastAPI Backend
Bash

uvicorn src.main:app --reload
The API will be available at http://127.0.0.1:8000.

Terminal 2: Start the Streamlit Frontend
Bash

streamlit run frontend/app.py
Your web browser should automatically open to the application at http://localhost:8501.

How to Use
Open your web browser and navigate to the Streamlit application URL (http://localhost:8501).

Use the file uploader to select one or more documents (PDF, TXT, PNG, JPG).

Click the "Assess Application" button.

Wait for the system to process the files.

View the final recommendation and the detailed assessment summary on the screen.