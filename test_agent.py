from app.agent import run_agent

question = "Check the health of demo-worker"

answer = run_agent(question)

print("\nOpsPilot Response:")
print(answer)