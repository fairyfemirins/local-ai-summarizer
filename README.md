# Local AI Summarizer

A privacy-focused CLI tool for generating quick summaries of text, files, or URLs using local AI models.

## Features
- Summarize text, files, or web pages.
- Supports `llama.cpp`, `ollama`, and other local models.
- No cloud dependency — 100% local execution.
- Simple CLI interface.

## Installation
```bash
# Copy the script to your PATH
cp local_ai_summarizer.py ~/.local/bin/local-ai-summarizer
chmod +x ~/.local/bin/local-ai-summarizer
```

## Usage
```bash
# Summarize text
local-ai-summarizer "Your text here"

# Summarize a file
local-ai-summarizer --file document.txt

# Summarize a URL
local-ai-summarizer --url https://example.com
```

## Technical Architecture
- **Backend:** `llama.cpp` or `ollama` for local inference.
- **CLI:** Python + `click` for user-friendly commands.
- **Input Handling:** Text, files, or web content extraction.

## Dependencies
- Python 3.6+
- `requests` (for URL fetching)
- `click` (for CLI)

## License
MIT