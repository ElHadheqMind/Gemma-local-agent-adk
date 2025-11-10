<div align="center">

# 🤖 Google ADK Agent with Ollama Gemma

### A Production-Ready Local AI Agent with Real-World Capabilities

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://google.github.io/adk-docs/)
[![Ollama](https://img.shields.io/badge/Ollama-Gemma-000000?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

**Built with ❤️ by [ElhadheqMind](https://www.elhadheqmind.com/)**

---

### 📑 Table of Contents

[Features](#-features) • [Prerequisites](#-prerequisites) • [Quick Start](#-quick-start) • [Usage](#-usage-examples) • [Architecture](#️-architecture) • [Tools](#️-available-tools) • [Configuration](#️-configuration) • [Development](#-development) • [API Reference](#-api-reference) • [Contributing](#-contributing)

---

![Agent Demo](agent.png)

</div>

---

## ✨ What Makes This Special?

<div align="center">

| 🔒 **Privacy First** | 🆓 **Zero Cost** | ⚡ **Production Ready** | 🛠️ **Extensible** |
|:---:|:---:|:---:|:---:|
| Runs 100% locally | No API keys needed | Clean & async | Easy to add tools |

</div>

---

## 🌟 Features

<table>
<tr>
<td width="50%">

### 🛠️ **Powerful Tools**

- **🕐 Time Tool** - Current date and time
- **🌤️ Weather Tool** - Real-time weather data
- **💱 Currency Tool** - Live exchange rates
- **😂 Joke Tool** - Random jokes with categories

</td>
<td width="50%">

### ✨ **Key Highlights**

- ✅ **100% Free APIs** - No keys required
- ✅ **Local LLM** - Complete privacy
- ✅ **Production Ready** - Clean responses
- ✅ **Async Support** - Modern patterns
- ✅ **Session Management** - Context aware
- ✅ **Custom Configuration** - Full control

</td>
</tr>
</table>

## 📋 Prerequisites

<div align="center">

| Requirement | Version | Description |
|------------|---------|-------------|
| 🐍 **Python** | 3.8+ | Programming language |
| 🦙 **Ollama** | Latest | Local LLM runtime |
| 📚 **Knowledge** | Basic | Python & async programming |

</div>

## 🚀 Quick Start

### Step 1️⃣: Install Ollama

<div align="center">

**👉 [Download Ollama](https://ollama.com/download)** for Linux, macOS, or Windows

</div>

### Step 2️⃣: Create Custom Tool-Enabled Model

Choose one of the following options:

<details>
<summary><b>Option A: Create Your Own Custom Model</b> (Recommended for learning)</summary>

```bash
# 1. Download the Gemma 1B GGUF model
# 2. Place gemma-3-1b-it-Q4_K_M.gguf in the same directory as Modelfile.txt
# 3. Create the custom model
ollama create gemma3-tool -f Modelfile.txt
```

</details>

<details>
<summary><b>Option B: Use Pre-configured Model</b> (Quick start)</summary>

```bash
ollama pull PetrosStav/gemma3-tools:4b
```

</details>

### Step 3️⃣: Install Python Dependencies

```bash
pip install google-adk requests
```

### Step 4️⃣: Run the Agent

<table>
<tr>
<td width="50%">

**🌐 Web Interface**
```bash
adk web
```

</td>
<td width="50%">

**💻 Command Line**
```bash
python agent.py
```

</td>
</tr>
</table>

## 💻 Usage Examples

### 🎯 Interactive Mode

```bash
$ python agent.py

💬 You: What time is it?
🤖 Agent is thinking...
✅ The current time is 2024-01-15 14:30:45 on Monday

💬 You: What's the weather in Paris?
🤖 Agent is thinking...
✅ The weather in Paris is 12°C and cloudy with 65% humidity

💬 You: Convert 100 USD to EUR
🤖 Agent is thinking...
✅ The exchange rate is 1 USD = 0.92 EUR. So 100 USD equals 92.00 EUR
```

### 🔧 Programmatic Usage

<table>
<tr>
<td width="50%">

**Production Mode** ✨
```python
from agent import get_final_response

response = get_final_response(
    "What's the weather in London?"
)
print(response)
# Output: The weather in London
# is 8°C and rainy
```

</td>
<td width="50%">

**Development Mode** 🔍
```python
from agent import run_agent

response = run_agent(
    "Tell me a programming joke"
)
# Shows: Session creation,
# tool calls, responses,
# and final output
```

</td>
</tr>
</table>

## 🏗️ Architecture

<div align="center">

### System Components

```mermaid
graph TD
    A[👤 User Query] --> B[🎯 Runner Manager]
    B --> C[🧠 Agent Brain]
    C --> D{Tools Needed?}
    D -->|Yes| E[🛠️ Tool Execution]
    D -->|No| F[💬 Direct Response]
    E --> G[📊 Results Processing]
    G --> F
    F --> H[✅ Final Response]

    style A fill:#4285F4,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#34A853,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#FBBC04,stroke:#333,stroke-width:2px,color:#000
    style E fill:#EA4335,stroke:#333,stroke-width:2px,color:#fff
    style H fill:#4285F4,stroke:#333,stroke-width:2px,color:#fff
```

</div>

### 🔄 Tool Execution Flow

<table>
<tr>
<td align="center">1️⃣</td>
<td><b>User Query</b></td>
<td>Runner receives the request</td>
</tr>
<tr>
<td align="center">2️⃣</td>
<td><b>Session Creation</b></td>
<td>Maintains conversation context</td>
</tr>
<tr>
<td align="center">3️⃣</td>
<td><b>Agent Analysis</b></td>
<td>Determines if tools are needed</td>
</tr>
<tr>
<td align="center">4️⃣</td>
<td><b>Tool Invocation</b></td>
<td>Structured function calls</td>
</tr>
<tr>
<td align="center">5️⃣</td>
<td><b>Tool Execution</b></td>
<td>Returns structured results</td>
</tr>
<tr>
<td align="center">6️⃣</td>
<td><b>Response Synthesis</b></td>
<td>Natural language generation</td>
</tr>
<tr>
<td align="center">7️⃣</td>
<td><b>Final Answer</b></td>
<td>Clean, conversational response</td>
</tr>
</table>

## 🛠️ Available Tools

<table>
<tr>
<td width="50%">

### 🕐 Time Tool
```python
get_current_time() -> dict
```
Returns current date, time, and day of the week.

### 🌤️ Weather Tool
```python
get_weather(city: str = "London") -> dict
```
Fetches real-time weather data including temperature, conditions, and humidity.

</td>
<td width="50%">

### 💱 Currency Tool
```python
get_exchange_rate(
    from_currency: str = "USD",
    to_currency: str = "EUR"
) -> dict
```
Gets live exchange rates between any two currencies.

### 😂 Joke Tool
```python
get_joke(category: str = "any") -> dict
```
Random jokes. Categories: `any`, `programming`, `misc`, `pun`, `dark`, `spooky`, `christmas`.

</td>
</tr>
</table>

## 📁 Project Structure

```
LocalAgent/
├── 🐍 agent.py                    # Main agent implementation
├── ⚙️  Modelfile.txt               # Custom Ollama model configuration
├── 📦 __init__.py                 # Package initialization
├── 🖼️  agent.png                   # Demo screenshot
├── 🖼️  adk.png                     # ADK web interface screenshot
├── 📚 README.md                   # Documentation (you are here)
└── 📄 MEDIUM_ARTICLE_OLLAMA_GEMMA_TOOLS.md  # Detailed tutorial
```

## ⚙️ Configuration

<details>
<summary><b>📝 Custom Modelfile Configuration</b></summary>

The `Modelfile.txt` defines how Ollama handles tool calls:

```dockerfile
FROM gemma-3-1b-it-Q4_K_M.gguf
TEMPLATE """
{{- if .Tools }}
You are a helpful assistant with the ability to call tools.

**Available tools (in JSON format):**
{{ range .Tools }}
{{ . }}
{{ end }}

**Tool call format:**
<tool_call>
{"name": "tool_name", "parameters": {"param1": "value1"}}
</tool_call>
{{- end }}
"""
```

</details>

<details>
<summary><b>🤖 Agent Configuration</b></summary>

Modify the agent's behavior in `agent.py`:

```python
root_agent = Agent(
    name='InfoAgent',
    model=LiteLlm(model='ollama_chat/gemma3-tool:latest'),
    description='A helpful assistant with time, weather, currency, and joke tools',
    instruction="""Your custom instructions here...""",
    tools=[get_current_time, get_weather, get_exchange_rate, get_joke]
)
```

</details>

## 🔧 Development

<details>
<summary><b>➕ Adding New Tools</b></summary>

**Step 1:** Define your tool function

```python
def my_custom_tool(param: str) -> dict:
    """Tool description for the LLM."""
    # Your implementation
    return {"status": "success", "data": result}
```

**Step 2:** Add to agent's tools list

```python
root_agent = Agent(
    # ... other config
    tools=[
        get_current_time,
        get_weather,
        get_exchange_rate,
        get_joke,
        my_custom_tool  # Your new tool
    ]
)
```

</details>

<details>
<summary><b>🐛 Debug Mode</b></summary>

Enable full pipeline visibility:

```python
# In agent.py, change:
response = get_final_response(query)  # ✨ Production
# To:
response = run_agent(query)  # 🔍 Development
```

**Debug output includes:**
- Session creation details
- Tool call invocations
- Tool response data
- LLM reasoning steps
- Final response generation

</details>

## 📚 API Reference

<details>
<summary><b>📖 Main Functions</b></summary>

### `get_final_response()`

**Production function** - Returns only the final response

```python
def get_final_response(
    user_query: str,
    app_name: str = "InfoAgent",
    user_id: str = "user_1"
) -> str
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `user_query` | `str` | Required | The user's question |
| `app_name` | `str` | `"InfoAgent"` | Application identifier |
| `user_id` | `str` | `"user_1"` | User identifier |

**Returns:** `str` - The agent's clean response

---

### `run_agent()`

**Development function** - Full pipeline visibility

```python
def run_agent(
    user_query: str,
    app_name: str = "InfoAgent",
    user_id: str = "user_1"
) -> str
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `user_query` | `str` | Required | The user's question |
| `app_name` | `str` | `"InfoAgent"` | Application identifier |
| `user_id` | `str` | `"user_1"` | User identifier |

**Returns:** `str` - The agent's response with debug output

</details>

## 🤝 Contributing

<div align="center">

Contributions are welcome! Here's how you can help:

| 🛠️ Add Tools | 🐛 Fix Bugs | 📚 Improve Docs | 💡 Suggest Features |
|:---:|:---:|:---:|:---:|
| Create new tools | Report & fix issues | Enhance documentation | Share your ideas |

### 🌟 Show Your Support

If you find this project helpful, please consider:

⭐ **Star this repository** • 🔀 **Fork and contribute** • 📢 **Share with others** • 💬 **Open discussions**

</div>

## 📄 License

<div align="center">

This project is open source and available under the **MIT License**.

</div>

## 🙏 Acknowledgments

<div align="center">

| Technology | Purpose |
|:---:|:---:|
| **Google ADK** | Agent Development Kit framework |
| **Ollama** | Local LLM runtime |
| **Gemma** | Google's open-source language model |
| **Free APIs** | wttr.in, exchangerate-api.com, JokeAPI |

</div>

---

<div align="center">

## 👨‍💻 About the Developer

<img src="https://github.com/ElHadheqMind.png" width="100" height="100" style="border-radius: 50%;" alt="ElhadheqMind">

### **ElhadheqMind**
*Open Source AI Organization*

[![Website](https://img.shields.io/badge/🌐-Website-blue?style=for-the-badge)](https://www.elhadheqmind.com/)
[![GitHub](https://img.shields.io/badge/💻-GitHub-black?style=for-the-badge)](https://github.com/ElHadheqMind)

---

### 📞 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Built with ❤️ using Google ADK and Ollama**

*Empowering developers with local AI solutions*

</div>

