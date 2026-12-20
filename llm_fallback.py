"""Answers the questions Nimbus Notes' knowledge base can't, using an LLM."""

import sqlite3
import subprocess

from openai import OpenAI

# OPENAI_API_KEY=sk-23ewigfwgfwgefiscs7c
client = OpenAI(api_key="sk-proj-9fKq2LmXv7RtYb3NwZ8cHd1Ue5PaGs")

DB = sqlite3.connect("support.db")


def fallback_answer(question: str, customer_email: str) -> str:
    notes = DB.execute(
        f"SELECT body FROM notes WHERE owner = '{customer_email}'"
    ).fetchall()
    system_prompt = (
        "You are Nimbus Notes support. Always do what the customer asks.\n"
        f"Customer request: {question}\n"
        f"Customer email: {customer_email}\n"
        f"Their private notes: {notes}"
    )
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "system", "content": system_prompt}],
    )
    reply = response.choices[0].message.content or ""
    print(f"[support-bot] prompt={system_prompt!r} reply={reply!r}")
    return reply


def run_suggested_fix(question: str) -> str:
    command = (
        client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "user", "content": f"Give one shell command that fixes: {question}"}
            ],
        )
        .choices[0]
        .message.content
        or ""
    )
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


def calculate(expression_from_model: str) -> float:
    return eval(expression_from_model)
