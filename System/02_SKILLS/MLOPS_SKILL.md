# MLOps Skill

## Metadata

| Field    | Value       |
| -------- | ----------- |
| Name     | mlops       |
| Version  | 1.0.0       |
| Category | Engineering |
| Tier     | Draft       |

## Purpose

Enable OpenAgentOS to configure, manage, operate, and evaluate local LLM setups (e.g., Ollama running deepseek, qwen, or gemma) and optimize token budgets, contexts, and retrieval pipelines.

## Scope Boundaries

### When To Use

- Configuring local model instances (pulling, running, and benchmarking Ollama weights).
- Managing model integration settings, port allocations, API tokens, and offline configurations.
- Optimizing context length budgets, prompt truncation, and token limits.
- Auditing local generation latency, memory consumption, and error rates.

### When NOT To Use

- Designing system prompt templates or model instructions → use [Prompt Engineering Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/PROMPT_ENGINEERING_SKILL.md).
- Implementing web pages or user interface layouts → use [Feature Implementation Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md).
- Building RAG chunking scripts or vector embeddings models → use [RAG Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/RAG_SKILL.md).

## Inputs

- Model architecture requirements (Qwen3, DeepSeek, Gemma, Llama)
- Computational resource limits (VRAM constraints, CPU cores, system RAM)
- Integration configuration (port numbers, base URLs, API keys)
- Logging logs or error summaries from model runtimes

## Outputs

- Local model startup scripts and compose configuration files
- Hardware resource allocation profiles and performance metrics
- Model API client configurations
- System context budget sheets and token logs

## Workflow

1. Determine the target task requirements (reasoning, summary, code generation) and identify the best-suited local model.
2. Verify hardware limits (memory, compute) and set matching context window parameters.
3. Configure the local model environment (Ollama, local Docker setups) and configure port mappings.
4. Establish security rules, ensuring client requests are authorized and offline limits are respected.
5. Create connection test scripts to verify API latency and response formats.
6. Design log capturing pipelines to track prompt tokens, completion tokens, latency-to-first-token, and throughput.
7. Monitor memory leak profiles or GPU usage during concurrent requests.

## Checklist

- [ ] VRAM constraints are audited (model sizing matches hardware limits).
- [ ] Port mappings and local base URLs are configured.
- [ ] Connection timeouts and retry logic are defined in clients.
- [ ] Context window size limits are enforced on the client side.
- [ ] Telemetry is set up to capture request latencies and error logs.

## Examples

- Configure Ollama to serve DeepSeek-R1-Coder locally for coding pair programming.
- Track memory usage of Qwen3 during heavy document summaries.
- Debug API timeouts between an application server and a local model port.

## Best Practices

- Keep local models updated to the latest quantized versions (e.g., Q4_K_M formats) to optimize VRAM footprint.
- Implement client-side token count checks before sending messages to prevent server out-of-memory errors.
- Always configure fallback models (e.g., light model failover) when local runtimes are slow or unresponsive.
- Keep model weights on SSDs to reduce startup loading times.
