# LangChain Practice Repository

A collection of practice scripts and examples for learning LangChain framework with various AI models and tools.

## 🚀 Quick Start

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your API keys
4. Run any script: `python examples/basic/simple_chain.py`

## 📁 Project Structure

```
├── examples/
│   ├── basic/              # Basic LangChain concepts
│   ├── chains/             # Chain implementations
│   ├── parsers/            # Output parsers
│   ├── tools/              # Tool usage examples
│   ├── vectorstores/       # Vector database examples
│   └── applications/       # Complete applications
├── data/                   # Sample data files
├── docs/                   # Documentation
├── tests/                  # Test files
├── requirements.txt        # Dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## 🔧 Environment Setup

Required API keys:
- `GOOGLE_API_KEY` - Google Gemini API
- `OPENAI_API_KEY` - OpenAI API
- `HUGGINGFACEHUB_API_TOKEN` - HuggingFace API
- `PINECONE_API_KEY` - Pinecone Vector Database

## 📚 Examples Overview

### Basic Concepts
- **Simple Chain**: Basic prompt → LLM → output pipeline
- **Templates**: Working with prompt templates
- **Messages**: Chat message handling

### Chains
- **Sequential Chain**: Multiple step processing
- **Parallel Chain**: Concurrent processing
- **Conditional Chain**: Branching logic
- **Runnable Chains**: Advanced chain patterns

### Output Parsers
- **String Parser**: Basic text output
- **JSON Parser**: Structured JSON output
- **Pydantic Parser**: Type-safe parsing

### Tools & Agents
- **Custom Tools**: Creating custom functions
- **Tool Binding**: Connecting tools to models
- **Search Tools**: DuckDuckGo integration

### Vector Stores
- **ChromaDB**: Local vector storage
- **Pinecone**: Cloud vector database
- **Embeddings**: Text embedding generation

### Applications
- **Chatbot**: Interactive chat interface
- **YouTube Chatbot**: Video transcript Q&A
- **Wikipedia Retriever**: Knowledge base queries

## 🐛 Known Issues

Several code quality improvements needed:
- Add error handling for API calls
- Fix typos in variable names
- Improve input validation
- Add proper logging

## 🤝 Contributing

This is a personal practice repository. Feel free to fork and adapt for your own learning.

## 📄 License

MIT License - Feel free to use for educational purposes.