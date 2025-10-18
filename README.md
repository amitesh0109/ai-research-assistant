# 🔍 AI Research Assistant

An intelligent research assistant powered by multi-agent AI system. Simply provide a topic, and it autonomously searches the web, analyzes findings, and generates a comprehensive research report with citations.

## ✨ Features

- 🤖 **Multi-Agent System** - Specialized agents working together (Researcher + Writer)
- 🌐 **Autonomous Web Search** - Finds and extracts information from multiple sources
- 📝 **Professional Reports** - Well-structured markdown reports with citations
- 💾 **Automatic Saving** - Reports saved to organized folder structure
- 🎯 **Context Awareness** - Agents share information seamlessly

## 🎥 Demo
```
Research topic: Latest trends in AI agents for 2025

🔍 Researcher Agent:
  → Searches web for relevant sources
  → Extracts key information
  → Identifies trends and insights

✍️ Writer Agent:
  → Receives research findings
  → Organizes into structured report
  → Adds citations and conclusions
  → Saves to markdown file

✅ Report saved: reports/latest_trends_in_ai_agents_for_2025.md
```

## 🛠️ Tech Stack

- **AI Framework**: CrewAI for multi-agent orchestration
- **LLM**: Google Gemini 1.5 Pro
- **Search API**: DuckDuckGo (free, no API key needed)
- **Language**: Python 3.12
- **Output Format**: Markdown

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/amitesh0109/ai-research-assistant.git
cd ai-research-assistant
```

2. **Create virtual environment**
```bash
python3 -m venv resenv
source resenv/bin/activate  # On Windows: resenv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install crewai crewai-tools python-dotenv duckduckgo-search
```

4. **Set up environment variables**

Create a `.env` file:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your free Gemini API key at: https://aistudio.google.com/app/apikey

## 💻 Usage

**Run the assistant:**
```bash
python research_agent.py
```

**Enter any research topic:**
```
Research topic: Benefits of meditation for mental health
Research topic: Latest developments in quantum computing
Research topic: Best practices for remote team management
```

**Find your reports:**
```bash
ls reports/
cat reports/your_topic_name.md
```

## 📂 Project Structure
```
ai-research-assistant/
├── research_agent.py      # Main application
├── reports/              # Generated research reports
│   └── *.md
├── .env                  # API keys (not in git)
├── .gitignore
└── README.md
```

## 🧠 How It Works

### **Multi-Agent Architecture:**

**1. Researcher Agent** 🔍
- **Role**: Find comprehensive information
- **Tools**: Web search (DuckDuckGo)
- **Output**: Research findings with sources

**2. Writer Agent** ✍️
- **Role**: Create structured reports
- **Tools**: File operations
- **Input**: Researcher's findings (via context)
- **Output**: Professional markdown report

### **Workflow:**
```
User Input → Researcher (searches web) → Writer (creates report) → Saved File
```

**Key Feature: Context Passing**
The Writer agent automatically receives the Researcher's findings through CrewAI's context mechanism, enabling seamless collaboration.

## 🎯 Key Learning Outcomes

This project demonstrates:
- Multi-agent system design and orchestration
- Agent collaboration with context passing
- External API integration (web search)
- Autonomous task execution
- Report generation and file operations
- Production-ready error handling

## 📊 Example Report Structure

Generated reports include:
- **Overview**: Introduction to the topic
- **Key Findings**: Main insights from research
- **Detailed Analysis**: In-depth information
- **Sources**: All sources cited with URLs
- **Conclusion**: Summary and takeaways

## 🔮 Future Enhancements

- [ ] Add Analyst agent (middle layer for deeper insights)
- [ ] PDF export functionality
- [ ] Multiple report formats (executive summary, technical deep-dive)
- [ ] Image and chart generation
- [ ] Citation management (APA, MLA formats)
- [ ] Web interface
- [ ] Research history and caching
- [ ] Parallel search across multiple engines

## 🤝 Contributing

Feel free to fork and submit pull requests!

## 📄 License

MIT License - free to use for your projects!

## 👨‍💻 Author

**Amitesh Anirudhan**
- Building production AI agent systems
- Exploring multi-agent architectures
- Transitioning to AI Engineering

## 🙏 Acknowledgments

- Built with [CrewAI](https://www.crewai.com/)
- Powered by [Google Gemini](https://ai.google.dev/)
- Search via [DuckDuckGo](https://duckduckgo.com/)

---

⭐ Star this repo if you found it useful!