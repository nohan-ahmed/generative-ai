# LangChain Learning Path

A structured approach to learning LangChain concepts through practice examples.

## 🎯 Learning Objectives

By completing this learning path, you will understand:
- LangChain core concepts and architecture
- How to build chains for different use cases
- Working with various AI models and APIs
- Vector databases and embeddings
- Building complete AI applications

## 📚 Recommended Learning Order

### Phase 1: Fundamentals (Week 1)
1. **Basic Concepts** (`examples/basic/`)
   - `test.py` - Simple LLM interaction
   - `simple_chain.py` - Basic chain structure
   - `template.py` - Prompt templates
   - `message.py` - Chat messages
   - `embeddings.py` - Text embeddings

### Phase 2: Chains (Week 2)
2. **Chain Patterns** (`examples/chains/`)
   - `sequential_chain.py` - Step-by-step processing
   - `parallel_chain.py` - Concurrent execution
   - `conditional_chain.py` - Branching logic
   - `runnable_sequence.py` - Advanced sequencing
   - `runnable_parallel.py` - Advanced parallel processing
   - `runnable_branch.py` - Conditional branching
   - `runnable_lambda.py` - Custom functions

### Phase 3: Output Processing (Week 3)
3. **Output Parsers** (`examples/parsers/`)
   - `output_parsers.py` - Basic string parsing
   - `jsonoutputparser.py` - JSON structure parsing
   - `pydantic_demo.py` - Type-safe parsing
   - `with_structured_output.py` - Structured responses
   - `output_parsers2.py` - Advanced parsing

### Phase 4: Tools & Agents (Week 4)
4. **Tools Integration** (`examples/tools/`)
   - `custom_tool.py` - Creating custom tools
   - `tools_in_LangChain.py` - Using built-in tools
   - `tool_binding.py` - Connecting tools to models
   - `tool_calling.py` - Advanced tool usage

### Phase 5: Vector Databases (Week 5)
5. **Vector Stores** (`examples/vectorstores/`)
   - `chromaBD.py` - Local vector storage
   - `pineconeDB.py` - Cloud vector database

### Phase 6: Applications (Week 6)
6. **Complete Applications** (`examples/applications/`)
   - `chatbot.py` - Interactive chat interface
   - `wikipediaRetriever.py` - Knowledge retrieval
   - `webBaseLoader.py` - Web content processing
   - `youTubeChatbot.py` - Video transcript Q&A

## 🔧 Practice Exercises

### Week 1 Exercises
- [ ] Modify `simple_chain.py` to use different prompt templates
- [ ] Create a chain that processes multiple inputs
- [ ] Experiment with different embedding models

### Week 2 Exercises
- [ ] Build a sequential chain for document summarization
- [ ] Create a parallel chain for sentiment analysis
- [ ] Implement conditional logic based on input type

### Week 3 Exercises
- [ ] Parse structured data from LLM responses
- [ ] Create custom Pydantic models for your use case
- [ ] Handle parsing errors gracefully

### Week 4 Exercises
- [ ] Create a custom tool for your specific needs
- [ ] Build an agent that uses multiple tools
- [ ] Implement tool selection logic

### Week 5 Exercises
- [ ] Set up a local ChromaDB instance
- [ ] Implement similarity search
- [ ] Compare different embedding strategies

### Week 6 Exercises
- [ ] Build a domain-specific chatbot
- [ ] Create a document Q&A system
- [ ] Implement conversation memory

## 🎓 Assessment Checklist

Mark completed when you can:
- [ ] Explain LangChain's core architecture
- [ ] Build chains for different use cases
- [ ] Handle errors and edge cases
- [ ] Work with vector databases
- [ ] Deploy a complete application
- [ ] Debug and optimize performance

## 🚀 Next Steps

After completing this path:
1. Explore LangChain agents and multi-agent systems
2. Learn about LangSmith for monitoring and debugging
3. Study production deployment patterns
4. Contribute to open-source LangChain projects