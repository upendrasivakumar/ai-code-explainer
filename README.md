🧠 AI Code Explainer

Paste any code snippet and get a clear, step-by-step explanation powered by Groq + LLaMA 3.3 — built for students and beginners who want to actually understand code, not just run it.


1. What is this project about?
AI Code Explainer is an interactive web app that takes any code snippet and explains it in plain, structured language using AI. Users choose between a Beginner mode (simple analogies, no jargon) and an Advanced mode (technical depth, complexity analysis). An optional Bug Detection feature scans the code for potential issues and suggests fixes. The explanation can be downloaded as a Markdown file.
The goal is to make code readable for everyone — whether you are a student seeing a for loop for the first time, or a developer reviewing unfamiliar logic before a code review.

2. What stack is used?
LayerTechnologyFrontend / UIStreamlitAI / LLMGroq API with llama-3.3-70b-versatileLanguagePython 3.9+Configpython-dotenv (.env for API key)
No database. No Docker. No backend server. Just Python and a browser.

3. What problem does this project solve?
Reading code — even your own from a few weeks ago — is hard. Most learning resources are either too basic or too advanced for where you actually are.
This tool solves that by:

Adapting to skill level — Beginner mode uses analogies and avoids jargon; Advanced mode covers time complexity, design patterns, and edge cases.
Supporting 18+ languages — Python, JavaScript, Java, C++, SQL, Rust, and more. Auto-detects the language if you don't pick one.
Walking through code step by step — breaks code into numbered logical blocks with the snippet shown before each explanation.
Catching bugs proactively — optional Bug Detection highlights logic errors, security issues, and code smells.
Downloadable output — save the full explanation as a .md file for notes or sharing.

Perfect for students, bootcamp learners, and junior developers who want to build real understanding.

4. How to run the project
Prerequisites

Python 3.9 or higher
A free Groq API key (free, no credit card needed)


Step 1 — Create your project folder
powershellmkdir ai-code-explainer
cd ai-code-explainer

Step 2 — Install required libraries
powershellpip install streamlit groq python-dotenv

Step 3 — Create your .env file
Create a file named .env in the project folder and paste:
GROQ_API_KEY=your-groq-api-key-here
Replace your-groq-api-key-here with your actual key from console.groq.com.

Step 4 — Create your .gitignore
.env
__pycache__/
*.pyc

Step 5 — Create your requirements.txt
streamlit
groq
python-dotenv

Step 6 — Create app.py
Copy the full app.py code from this repository into your project folder.

Step 7 — Run the app
powershellstreamlit run app.py
The app opens automatically at http://localhost:8501.

How to use it

Paste your code into the left panel
Select the programming language (or leave as Auto-detect)
Choose Beginner or Advanced mode in the sidebar
Optionally enable Bug Detection
Click ✨ Explain Code
Read the structured explanation on the right
Download it as a .md file if needed


What your app can do
FeatureDetailsCode inputPaste any code up to ~5000 charactersLanguage support18+ languages + Auto-detectBeginner modePlain English, analogies, no jargonAdvanced modeComplexity analysis, patterns, edge casesStep-by-step walkthroughCode broken into numbered logical blocksKey conceptsLists every programming concept usedComplexity analysisTime & space complexity with reasoningBug detectionOptional — finds bugs, security issues, code smellsOutput languageEnglish, Hindi, Spanish, French, German, Telugu, TamilDownloadSave full explanation as .md file

Your folder structure
ai-code-explainer/
├── app.py
├── .env
├── .gitignore
└── requirements.txt

Troubleshooting
ProblemFixAuthenticationErrorCheck your .env file has the correct GROQ_API_KEY.env not loadingMake sure .env is in the same folder as app.pyModuleNotFoundError: groqRun pip install groqApp doesn't startRun cd ai-code-explainer first, then streamlit run app.pyExplanation cuts offCode is too long — paste a smaller snippet (under 5000 chars)Auto-detect wrong languageSelect the language manually in the sidebar