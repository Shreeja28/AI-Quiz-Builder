# 🧠 AI-Powered Knowledge Quiz Builder

## Overview

AI-Powered Knowledge Quiz Builder is a web application that automatically generates multiple-choice quizzes based on a user-provided topic using Google's Gemini AI model.

Users can enter any topic, generate a quiz containing five MCQs, answer the questions, and instantly view their score along with the correct answers.

---

## Features

* Generate quizzes from any topic
* Five multiple-choice questions per quiz
* Four options for each question
* Automatic evaluation of answers
* Display final score
* Show correct answers after submission
* Interactive web interface using Streamlit

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI Model

* Gemini 1.5 Flash

### Libraries Used

* streamlit
* google-generativeai
* python-dotenv
* json
* os

---

## Project Structure

```text
AI_Quiz_Builder
│
├── app.py
├── quiz_generator.py
├── .env
├── requirements.txt
├── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>

cd AI_Quiz_Builder
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Gemini API Key

Create a `.env` file.

```env
GEMINI_API_KEY=your_api_key_here
```

---

## Run Application

```bash
streamlit run app.py
```

---

## System Architecture

```text
User
 │
 ▼
Streamlit Interface
 │
 ▼
Enter Topic
 │
 ▼
Prompt Generation
 │
 ▼
Gemini API
 │
 ▼
Generate MCQs
 │
 ▼
JSON Response
 │
 ▼
Display Quiz
 │
 ▼
User Answers
 │
 ▼
Evaluation Module
 │
 ▼
Score Calculation
 │
 ▼
Results Display
```

---

## AI Integration

Gemini AI is integrated through the Google Generative AI Python SDK.

The application sends a prompt containing the user-selected topic to Gemini.

Example prompt:

```text
Generate exactly 5 MCQ questions about Python Programming.

Each question should contain:
- question
- four options
- correct_answer

Return only valid JSON.
```

Gemini generates quiz questions dynamically and returns them in JSON format, which is parsed and displayed in the Streamlit interface.

---

## Technical Decisions

### Why Streamlit?

* Rapid development
* Minimal frontend code
* Easy deployment

### Why Gemini?

* Free API tier
* High-quality text generation
* Easy Python integration

### Why JSON Output?

* Easy parsing
* Structured data format
* Simplifies evaluation logic

---

## Future Improvements

* Quiz history storage
* Difficulty levels
* Timer-based quizzes
* Wikipedia-based context retrieval
* Explanations for answers

---

## Author

Shreeja M. Barve

Computer Engineering Student
PICT, Pune
