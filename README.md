Notebook Studio AI
A NotebookLM-inspired learning workspace built with Python, Streamlit, and the Groq API. Create notebooks, add documents or web pages, ask source-grounded questions, and generate study materials.
Features
- Multiple notebooks with create, rename, and delete controls.
- Add sources from PDF, DOCX, TXT, and public web-page URLs.
- Extracted-text previews and source removal.
- Notebook summaries and source-grounded Q&A with source-name citations.
- Studio generation: study guides, FAQs, flashcards, and quizzes.
- Three modes: Notebook, General AI Chat, and Web Research.
- Streamlit-based responsive layout with a sidebar, tabs, and chat interface.
- Groq model: llama-3.3-70b-versatile.
Project files
notebook-studio-ai/
├── app.py
├── requirements.txt
└── README.md
Run locally
1. Install Python 3.10 or newer.
2. Clone/download this project and open a terminal in its folder.
3. Create and activate a virtual environment (recommended):
   Windows
   python -m venv .venv
   .venv\Scripts\activate
   macOS/Linux
   python -m venv .venv
   source .venv/bin/activate
4. Install packages:
   pip install -r requirements.txt
5. Create a folder named .streamlit, then create .streamlit/secrets.toml inside it:
   GROQ_API_KEY = "paste_your_groq_api_key_here"
   Get an API key from the Groq Console. Never commit secrets.toml or paste your key into app.py.
6. Start the app:
   streamlit run app.py
Deploy on GitHub and Streamlit Community Cloud
1. Create a new GitHub repository.
2. Upload only app.py, requirements.txt, and README.md.
3. Do not upload .streamlit/secrets.toml. Add it to .gitignore if you create it locally.
4. Open Streamlit Community Cloud and sign in with GitHub.
5. Choose Create app, select your repository, branch, and app.py.
6. In the app's Advanced settings / Secrets area, add:
   GROQ_API_KEY = "your_groq_api_key_here"
7. Deploy. Streamlit installs dependencies from requirements.txt.
How to use
1. Create a notebook from the sidebar.
2. Upload PDF, DOCX, or TXT files, or add a public URL.
3. Open Ask notebook to summarize sources or ask questions.
4. Open Studio to generate a study guide, FAQs, flashcards, or a quiz.
5. Switch to General chat for unrestricted AI chat or Web research for search-snippet-based research.
Important behavior and limitations
- Session storage: notebooks and chat history are held in Streamlit session state. They are not a permanent database and may reset when the session restarts or the app is redeployed. Download generated study material before leaving.
- PDF extraction: text-based PDFs work best. Scanned/image-only PDFs need OCR, which is not included.
- URL import: imports readable text from public HTML pages. Sites that block automated requests, require login, or heavily render content with JavaScript may not work.
- Web research: this implementation queries DuckDuckGo's HTML results and summarizes the returned titles/snippets. It does not crawl or verify the full linked pages. Treat it as a research starting point and open the cited links to verify important claims.
- Citations: notebook answers are instructed to cite the exact source names provided to the model. These are source-level citations, not page/line citations; verify important claims against the original document.
- Context limits: source text is capped per source and sent as context to the model. Very large collections may exceed model context limits or produce less complete answers.
- API usage: Groq API access, rate limits, model availability, and pricing are controlled by Groq. If the selected model is retired or unavailable, update the model name in app.py.
- Privacy: uploaded source text is sent to Groq when you request AI features. URL text is fetched by the app. Do not upload confidential or sensitive documents unless you are comfortable with those services' data handling terms.
Testing status
The project was checked for Python syntax using ast.parse during packaging. A live end-to-end test of Groq calls, external URL fetching, PDF/DOCX extraction, and Streamlit Cloud deployment was not performed in this environment. Configure a valid API key and follow the local run instructions to test those integrations in your own environment.
