# single-agent-langraph — OpenGAP Format

**Source framework**: LangGraph  
**Target framework**: OpenGAP (spec_version 0.1.0)  
**Source repository**: https://github.com/patel-lyzr/single-agent-langraph  
**Translated by**: Framework Translator Agent v2.0.0

---

## What this agent does

A helpful general-purpose assistant that uses a **ReAct-style loop** to reason and invoke
tools when relevant. It can evaluate mathematical expressions and count words in text.

Original architecture: `LangGraph StateGraph` → `agent_node` → conditional routing →
`ToolNode(calculator, word_count)` → back to `agent_node` → `END`.

---

## File structure

```
single-agent-langraph/
├── agent.yaml                          ← Agent manifest (model, skills, tools, env)
├── SOUL.md                             ← Agent identity, instructions, values
├── RULES.md                            ← Constraints, guardrails, translation notes
├── skills/
│   └── general-assistant/
│       └── SKILL.md                   ← Primary skill: reason + invoke tools + respond
└── tools/
    ├── calculator.yaml                 ← Tool interface: evaluate math expressions
    ├── calculator.py                   ← Tool implementation (sandboxed eval)
    ├── word-count.yaml                 ← Tool interface: count words in text
    └── word-count.py                  ← Tool implementation (str.split())
```

---

## Running with OpenGAP / gitagent

```bash
# Validate the agent structure
opengap validate .

# Run the agent
export OPENAI_API_KEY=sk-...
gitagent --dir . --message "What is 17 * 6 + 4?"
```

---

## Environment variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `OPENAI_API_KEY` | ✅ Yes | — | OpenAI API key |
| `OPENAI_MODEL` | No | `gpt-4o` | Override the model |

---

## Translation notes

| Concept | Source (LangGraph) | OpenGAP | Fidelity |
|---|---|---|---|
| Agent node + system prompt | `agent_node` + `SYSTEM_PROMPT` | `SOUL.md` + `skills/general-assistant/SKILL.md` | Direct |
| Calculator tool | `@tool calculator` | `tools/calculator.yaml` + `tools/calculator.py` | Direct |
| Word count tool | `@tool word_count` | `tools/word-count.yaml` + `tools/word-count.py` | Direct |
| ReAct conditional routing | `should_continue` + `add_conditional_edges` | Skill step instructions + runtime tool dispatch | Adapted |
| Model binding | `ChatOpenAI(model="gpt-4o", temperature=0).bind_tools(tools)` | `model.preferred: openai:gpt-4o` + `temperature: 0` | Direct |
| No persistent memory | `graph.compile()` (no checkpointer) | No `memory/MEMORY.md` | Direct |
| BedrockAgentCore wrapper | `BedrockAgentCoreApp` + `@app.entrypoint` | ⚠️ Not representable — see RULES.md | Lossy |
