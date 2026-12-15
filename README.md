# 🔍 Exa Search Engine

> A lightweight Python-powered search engine that uses the **Exa API** to search the web and generate concise AI-powered summaries.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)
![API](https://img.shields.io/badge/API-Exa-orange)

---

## ✨ Overview

This project demonstrates how to build a simple AI search engine using the **Exa API**.

Instead of returning only search results, the application:

- 🌐 Searches the web
- 📄 Collects relevant content snippets
- 🤖 Uses AI to summarize the information
- 🖥️ Displays a clean answer directly in the terminal

The goal is to keep the project **simple**, **easy to understand**, and **easy to extend**.

---

## 🚀 Features

- 🔎 Perform real-time web searches using the Exa API
- 🤖 AI-generated summaries from search results
- 🔐 Secure API key management with `.env`
- 📦 Lightweight and beginner-friendly
- 🛠️ Easy to customize and expand
- 📖 Clean project structure

---

## 📁 Project Structure

```
Exa-Search-Engine/
│
├── main.py          # Main application
├── .env             # API key (not uploaded)
├── .gitignore       # Ignore secrets & cache files
├── requirements.txt # Project dependencies
├── LICENSE          # MIT License
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/exa-search-engine.git

cd exa-search-engine
```

---

### 2. Create a virtual environment (Optional)

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Add your Exa API Key

Create a file named

```
.env
```

Add your API key:

```env
EXA_API_KEY=your_api_key_here
```

---

### 5. Run the project

```bash
python main.py
```

---

## 💻 Example Output

```
Enter your search query:

> What is Quantum Computing?

Searching...

------------------------------------

Quantum computing is a computational approach
that leverages quantum mechanics to solve
certain classes of problems significantly
faster than classical computers...
```

---

## 🛠️ Technologies Used

- 🐍 Python
- 🌐 Exa API
- 📦 python-dotenv
- HTTP Requests

---

## 🔒 Security

This project keeps sensitive credentials secure by storing them inside a `.env` file.

The `.gitignore` prevents:

- `.env`
- `__pycache__/`
- `.venv/`
- `.idea/`
- `.vscode/`

from being uploaded to GitHub.

---

## 🚧 Future Improvements

Some ideas for future development:

- 🌍 Interactive command-line interface
- 🎨 Web interface with Flask or Streamlit
- 📑 Search history
- ⭐ Favorite searches
- 📚 Export results to PDF or Markdown
- 🔍 Search filters
- 📊 Better formatting of summaries
- 🤝 Multiple AI providers

---

## 🤝 Contributing

Contributions are welcome!

If you'd like to improve this project:

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push to your branch

```bash
git push origin feature/new-feature
```

5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License**.

Feel free to use, modify, and distribute it.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

It helps others discover the project and motivates future improvements.

---

## 👨‍💻 Author

**Ainaa Arissa**

Computer Science Student | Software Engineering | AI | Cloud Computing

GitHub: https://github.com/gunforawhile

---

> *"Search smarter. Summarize faster. Learn better."* 🚀
