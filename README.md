🧠 Brain Byte – AI-Powered Learning Platform

Making Learning Smarter, One Byte at a Time!

Brain Byte is an AI-powered educational platform designed to make learning easier, smarter, and more interactive. It helps students convert study materials and lecture recordings into useful learning resources using Artificial Intelligence.

Students can upload notes, generate summaries, create flashcards and quizzes, and interact with an AI chatbot to understand their study materials.

 🚀 Features

 1. 📄 Upload Study Materials

- Upload PDF study notes.
- Access uploaded notes through the My Notes section.
- Open and explore individual study materials.

 2. 📝 AI-Powered Summarization

- Generate structured summaries from uploaded PDF notes.
- Organize content using headings and bullet points.
- Simplify lengthy study materials for easier revision.

 3. 🃏 AI Flashcard Generation

- Automatically generate question-and-answer flashcards from PDF notes.
- Display page references for revision.
- Generate flashcards on any topic using Live Flashcards.

4. 📚 AI Quiz Generation

- Generate quizzes from uploaded study materials.
- Create Easy, Moderate, and Difficult questions.
- Generate multiple-choice questions for practice.

 5. 🤖 AI Chatbot

- Ask questions related to uploaded study materials.
- Receive AI-generated educational explanations.
- Get answers based on uploaded PDF content.

 6. 🎙️ Lecture Audio Processing

- Upload lecture audio recordings.
- Convert audio into text using AI speech recognition.
- Generate summaries and flashcards from lecture transcriptions.
- Generate quizzes based on lecture content.

 7. 💡 Live Learning Features

- Generate summaries on any topic.
- Create flashcards without uploading PDF notes.
- Generate quizzes using topic-based learning content.

 🛠️ Technology Stack

| Component             | Technology            |
| --------------------- | --------------------- |
| Frontend              | HTML, CSS, JavaScript |
| Backend               | Python                |
| Framework             | Flask                 |
| AI Integration        | Groq API              |
| Language Model        | Llama 3.1             |
| Speech Recognition    | Whisper Large V3      |
| PDF Processing        | PyPDF2                |
| Markdown Rendering    | Markdown              |
| Environment Variables | Python-dotenv         |

📂 Project Structure

text
BrainByte/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/
│   ├── dashboard.html
│   ├── upload.html
│   ├── my_notes.html
│   ├── summary.html
│   ├── flashcards.html
│   ├── quiz.html
│   ├── chat.html
│   ├── lecture_audio.html
│   └── live_flashcards.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── utils/
│   ├── text_cleaner.py
│   ├── summarizer.py
│   ├── chunker.py
│   └── flashcard_generator.py
│
└── uploads/

 ⚙️ Installation and Setup

1. Clone the Repository

bash
git clone YOUR_GITHUB_REPOSITORY_URL


2. Navigate to the Project Directory

bash
cd BrainByte


 3. Create a Virtual Environment (Recommended)

bash
python -m venv venv


Activate it on Windows:

bash
venv\Scripts\activate


 4. Install Dependencies

bash
pip install -r requirements.txt


5. Configure the Groq API Key

Create a `.env` file in the root directory of the project.

Add the following:

env
GROQ_API_KEY=your_own_groq_api_key


Get your API key from:

[https://console.groq.com/](https://console.groq.com/)

Security Notice:

- Use your own Groq API key.
- Never share your actual API key.
- Never upload the `.env` file to GitHub.
- Keep secret credentials in environment variables.

6. Run the Application

bash
python app.py


🔒 Security

Add the following to your `.gitignore` file:

gitignore
.env
venv/
.venv/
__pycache__/
*.pyc
uploads/


This prevents sensitive environment variables, local environments, and uploaded user files from being committed to the repository.

 🧪 User Testing

The Brain Byte prototype was tested by 10 CSE students.

Testing activities included:

- Uploading study notes and lecture audio.
- Generating AI summaries, flashcards, and quizzes.
- Checking AI chatbot responses.
- Evaluating the dashboard and overall learning experience.

Feedback was collected to identify improvements in summary accuracy, file format support, chatbot response speed, and dashboard usability.

 🎯 Project Objective

The main objective of Brain Byte is to reduce students' manual study efforts by using Artificial Intelligence to convert learning materials into useful revision resources.

It provides a platform where students can upload notes, understand concepts, revise important topics, practice quizzes, and learn more effectively.

🔮 Future Enhancements

- Personalized AI study roadmaps.
- Improved summary accuracy for lengthy documents.
- Support for additional document formats.
- Enhanced chatbot response speed.
- Improved mobile responsiveness.
- Advanced learning analytics and weak-topic identification.
- Additional AI model integrations.

👨‍💻 Project Information

Project Name: Brain Byte – AI-Powered Learning Platform

Project Domain: Artificial Intelligence and Education Technology

Backend: Python with Flask

AI Integration: Groq API

Developed as an interdisciplinary academic project to improve the student learning experience through Artificial Intelligence.

---

🧠 Brain Byte – Making Learning Smarter, One Byte at a Time!
