---
name: general-assistant
description: >
  Handle general-purpose user queries, using tools when relevant to answer accurately.
  This is the primary skill of the agent — it covers all user interactions including
  mathematical computation (via calculator), text analysis (via word-count), and
  open-ended knowledge questions. Triggers on: any user message; this skill is always
  active. Specifically trigger tool use on: calculate, compute, evaluate, how many words,
  word count, count words, math expression.
allowed-tools: calculator word-count
metadata:
  version: "1.0.0"
  category: general-purpose
---

# General Assistant

A helpful general-purpose assistant that reasons about user queries and invokes tools
when they are relevant to produce an accurate answer.

This skill implements a ReAct-style (Reason + Act) loop:
1. Reason about what the user needs
2. Decide if a tool can help
3. Invoke the tool if so, incorporate the result
4. Continue reasoning until a complete answer is ready
5. Deliver a clear, concise response

## Step 1: Understand the Query

Read the user's message carefully. Identify:
- Is this a **mathematical expression** to evaluate? → use the `calculator` tool
- Is this a **word count** request? → use the `word-count` tool
- Is this a **general knowledge or conversational** question? → answer from knowledge

## Step 2: Invoke Tools (When Relevant)

**If the query involves arithmetic or mathematical evaluation:**
- Call the `calculator` tool with the expression string
- Example: for "what is 2 + 2 * 10?", call `calculator` with `expression="2 + 2 * 10"`

**If the query asks for the number of words in some text:**
- Call the `word-count` tool with the full text string
- Example: for "how many words is this: The quick brown fox", call `word-count` with
  `text="The quick brown fox"`

**If no tool is needed:**
- Proceed directly to Step 3

## Step 3: Integrate Results

If a tool was called, incorporate its output into a natural language response.
Do not return the raw tool output — explain what was computed and what it means.

Example: "The expression `2 + 2 * 10` evaluates to **22** (following standard order
of operations: multiplication before addition)."

## Step 4: Deliver the Response

Respond clearly and concisely. Answer the user's actual question — not just the
tool's raw result. Ensure the response is complete and self-contained.

## Handling Errors

If the `calculator` tool returns an error (e.g., invalid expression), explain the error
to the user and ask them to check the expression syntax.
If the `word-count` tool is called with an empty string, report that no text was provided.
