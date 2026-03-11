# Multi-Agent Software Development Mini Agency

This project demonstrates a simple multi-agent system where tasks are divided between specialized agents.

## Agents

1. Supervisor – manages workflow and routes tasks
2. Coder – generates Python code
3. Reviewer – checks the code for bugs and security issues

## Workflow

User Prompt → Supervisor → Coder → Supervisor → Reviewer

If reviewer finds issues → code goes back to coder.

## Run the Project

```bash
python main.py