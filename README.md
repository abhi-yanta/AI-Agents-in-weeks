
## D11: LLM Provider Benchmark

Tested 3 identical prompts across four providers.

| Provider | Prompt 1 | Prompt 2 | Prompt 3 |
|---|---:|---:|---:|
| Gemini | 2.39s | 2.85s | 2.67s |
| Groq | 1.60s | 2.73s | 0.94s |
| OpenRouter | 8.60s | 12.75s | 12.81s |
| Ollama | 99.26s | Interrupted | Interrupted |

### Observations
- Groq was the fastest cloud provider.
- Gemini delivered consistent response times.
- OpenRouter was slower in this test.
- Ollama ran locally but was too slow to complete all prompts.

Note: Results are from a single test run and may vary.
