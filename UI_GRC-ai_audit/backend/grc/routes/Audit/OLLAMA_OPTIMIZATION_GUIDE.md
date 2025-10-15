# Ollama Performance Optimization Guide

## Current Optimizations Applied:

### 1. **Reduced Token Limits:**
- Analysis: `1000 → 250 tokens` (75% reduction)
- Scoring: `900 → 300 tokens` (67% reduction)  
- Recommendations: `500 → 180 tokens` (64% reduction)

### 2. **Reduced Timeouts:**
- Analysis: `60s → 25s` (58% reduction)
- Scoring: `90s → 20s` (78% reduction)
- Recommendations: `30s → 15s` (50% reduction)

### 3. **Optimized Batch Processing:**
- Batch size: `5 → 8 requirements` (process more at once)
- Requirements limit: `10 → 8` (balanced for speed)
- Retries: `2 → 1 attempt` (faster failure)

### 4. **Shortened Prompts:**
- Document text: `3000 → 1000 chars` (67% reduction)
- Schema data: `1800 → 600 chars` (67% reduction)
- Descriptions: `unlimited → 80 chars` (truncated)

### 5. **Optimized AI Settings:**
- Temperature: `0.3 → 0.1` (more focused)
- Top_p: `0.9 → 0.7` (less randomness)

## Additional Ollama Server Optimizations:

### 1. **Start Ollama with Performance Flags:**
```bash
# Kill existing Ollama process
taskkill /f /im ollama.exe

# Start with optimized settings
ollama serve --host 127.0.0.1:11434 --num-thread 4 --num-gpu 1
```

### 2. **Model Optimization:**
```bash
# Pull a faster model (if available)
ollama pull llama3.2:1b  # Smaller, faster model

# Or optimize current model
ollama run llama3.2:3b --num-thread 4 --num-gpu 1
```

### 3. **System Optimizations:**
- Close unnecessary applications
- Ensure Ollama has enough RAM (4GB+ recommended)
- Use SSD storage for better I/O

### 4. **Test Performance:**
```bash
cd backend\grc\routes\Audit
python test_pure_ollama.py
```

## Expected Performance:
- **Document Analysis**: 5-15 seconds
- **Requirements Scoring**: 3-10 seconds  
- **Recommendations**: 2-8 seconds
- **Total per Document**: 10-33 seconds

## If Still Slow:
1. **Restart Ollama**: `ollama serve`
2. **Check System Resources**: Task Manager
3. **Try Smaller Model**: `ollama pull llama3.2:1b`
4. **Reduce Requirements**: Change `requirements[:8]` to `requirements[:5]`

## Monitoring:
- Check logs for "✅ AI analysis completed"
- Monitor response times in browser dev tools
- Use `test_pure_ollama.py` to benchmark
