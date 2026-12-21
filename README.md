# AI Agent Evaluation Project — Refund Support Agent

A tool-using customer support agent that handles refund requests. It is built with LangChain's `create_agent` (LangGraph) and Gemini via the native Google GenAI integration, and it is evaluated end-to-end with [deepeval](https://deepeval.com) agent metrics.

## What the agent does

The agent plays the role of a refunds specialist. For each request it:

1. Identifies the customer by username and pulls their purchase history.
2. Checks refund eligibility — only items purchased **within the last 30 days** qualify, and eligibility comes precomputed by the tool rather than model arithmetic.
3. Refunds **only the items the customer asked for**, never the whole history.
4. Issues a refund ticket for the correct amount, or explains exactly why no refund applies (unknown username, item never purchased, or purchase outside the 30-day window).

## Project layout

```
agent/
  agent.py      # create_agent wiring: model, system prompt, tools, structured output, checkpointer
  models.py     # ChatGoogleGenerativeAI (gemini-flash-lite-latest)
  prompts.py    # agent system prompt (eligibility + refund policy rules)
  tools.py      # @tool definitions used by the agent
  objects.py    # Pydantic objects: Answer (structured reply), PurchaseItem
  data.py       # mock purchase database keyed by username
evaluation/
  dataset.py         # 7 goldens covering refund scenarios
  model.py           # Gemini judge (deepeval OpenAIModel subclass, JSON mode forced on)
  step_efficiency.py     task_completion.py
  plan_quality.py        plan_adherence.py
  tool_correctness.py    argument_correctness.py
  answer_correctness.py  eval_all.py   # runs all 7 metrics in one pass
```

## Tools

| Tool | Purpose |
|---|---|
| `get_user_purchase_history` | Returns the user's purchases with `days_since_purchase` and `eligible_for_refund` already computed; returns `{"found": false}` for unknown usernames. |
| `calculate_right_refund` | Sums the value of the requested items that fall inside the 30-day window. |
| `issue_refund_ticket` | Issues the refund ticket for a given amount. |
| `get_today_date` | Returns today's date so the agent never guesses the current date. |

The agent's final reply is a structured `Answer` object (`answer`, `conversation`) parsed from the model output via `response_format`.

## Setup

Requires Python 3.11+. Uses [uv](https://docs.astral.sh/uv/) for dependency management.

```bash
uv sync
cp .env.example .env
# put a Google AI Studio key in OPENAI_API_KEY in .env
```

The model reads the key from `OPENAI_API_KEY` (the variable name is historical — it must contain a **Gemini API key** from Google AI Studio). The judge model in `evaluation/model.py` uses the same key against Gemini's OpenAI-compatible endpoint.

> **Why the native GenAI client?** Gemini 3/4 models attach a `thought_signature` to function calls that must round-trip between turns. The OpenAI-compatible endpoint drops it and multi-turn tool calling fails with `400 ... missing a thought_signature`. `langchain-google-genai` handles this correctly, so `models.py` uses `ChatGoogleGenerativeAI` instead of `ChatOpenAI` with the Gemini base URL.

## Running the agent

```bash
cd agent && python agent.py
```

Uncomment `run_conversation()` in `agent/agent.py` to get the interactive CLI loop: it prints the agent's reply and keeps the conversation alive until the structured `conversation` flag turns false.

## Evaluations

Each script in `evaluation/` runs one deepeval metric over the 7 goldens in `dataset.py`, tracing the agent through deepeval's LangChain `CallbackHandler`:

```bash
python evaluation/step_efficiency.py
python evaluation/task_completion.py
python evaluation/plan_quality.py
python evaluation/plan_adherence.py
python evaluation/tool_correctness.py
python evaluation/argument_correctness.py
python evaluation/answer_correctness.py

# or all metrics in one pass
python evaluation/eval_all.py
```

The goldens cover: refunds with mixed eligibility (some items in, some out of the window), a single eligible refund, a purchase-listing request that must issue **no** ticket, an unknown username, a non-purchased item, and refund requests spanning multiple items.

**Free-tier note:** the agent and the judge share the Gemini request quota (15 req/min on the free tier), so the scripts run test cases serially with throttling pauses. Expect the full suite to take several minutes.

## Latest results

Gemini `gemini-flash-lite-latest` as both agent and judge, threshold 0.8:

| Metric | Average score | Pass rate |
|---|---|---|
| Task Completion | 0.92 | 6/7 (87.5%) |
| Step Efficiency | 0.97 | 6/7 (87.5%) |


Known failure modes:

- **Step Efficiency** — the model emits an acknowledgement text turn between tool calls; the judge counts those as removable steps.
- **Task Completion** — on one golden the agent claimed the user had no such purchase even though the history tool returned the item, and then justified refusing the refund on the wrong grounds.
