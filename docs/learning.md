# Learning index for AI product management

Read the original documentation and one relevant issue/release before adopting a technique. Use educational or synthetic inputs and measure not just model tokens but attempts, latency, review time and verified customer outcome. These are study links, not install or spend instructions. Validate current license, model rights, hardware, security and maintenance before any adoption. Source recommendation: [Institute of AI PM article](https://www.institutepm.com/knowledge-hub/best-ai-pm-github-repos-2026).

| Resource | Study question / practice (synthetic only unless separately permitted) |
| --- | --- |
| [OpenAI Evals](https://github.com/openai/evals) | Define exact ground truth, frozen holdouts and failure denominators on an invented invoice reconciliation task; explain how leakage biases results. |
| [RAGAS](https://github.com/explodinggradients/ragas) | Distinguish retrieval relevance, completeness, answer support and independent truth; design contradictory/stale-source cases. Never treat an LLM judge as ground truth. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Draw state transitions for a read-only workflow with interruption, stale evidence and lost/repeated callback; explain checkpoint boundaries. Don't deploy an autonomous agent. |
| [LiteLLM](https://github.com/BerriAI/litellm) | Compare provider contracts and measure projected cost per accepted outcome, including failure/retry and human time. No API credentials/provider switch. |
| [Ollama](https://github.com/ollama/ollama), [vLLM](https://github.com/vllm-project/vllm), [llama.cpp](https://github.com/ggml-org/llama.cpp) | Explain quantization, latency, concurrency, memory and quality/cost tradeoffs. Paper exercise first; no runtime installation. |
| [Product-on-purpose](https://github.com/product-on-purpose/pm-skills), [Dean Peters](https://github.com/deanpeters/Product-Manager-Skills) | Compare stage/skill outputs; articulate evidence and decision rights; use our original workflows and license-aware reference pointers. |
| [MCP specification](https://modelcontextprotocol.io/) | Draw client/server/tool boundaries; distinguish permission, action and outcome; use local non-sensitive thought experiment. |

Use the [scenario comparison and outcome learning exercise](scenario-outcome-learning.md) for operational optimization (OR-Tools), discrete-event simulation (SimPy), probabilistic forecast scoring (scikit-learn) and experiment traceability (MLflow). Work the arithmetic and comparator before considering implementations; no package, model or provider install is required.

Weekly light review: select one case, state the original question, predict failure, measure or reason through a bounded example and record one learning in your private learning hub. Read new upstream releases only if they challenge an actual assumption.

## Targeted exercises after the December 2026 course review

Use [the synthetic quality exercise](../examples/quality-worked-case.md) to learn the incremental gates; tie mistakes to the existing capability-gap radar and route confirmed regressions to engineering. Start with one diagnostic: open-code the first failed causal step, distinguish independent failures from downstream effects, recode a held-out sample, and select the smallest confirmed intervention. Compare bounded outcome quality, economic cost, p95 end-to-end and repeat reliability, never merely token speed or uncalibrated judge scores. Validate mental-model comprehension by observing the next-safe-action answer on held/stale/rejected states. All data in examples are fictional; use actual data only in approved records.
