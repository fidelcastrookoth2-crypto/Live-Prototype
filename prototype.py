import os
from crewai import Agent, Task, Crew, Process

# 1. Agent Definitions
scout_agent = Agent(
    role='Scout Ingestion Specialist',
    goal='Gather and sanitize non-traditional financial indicators from informal traders.',
    backstory='Expert in reading transactional SMS logs, ledger summaries, and local marketplace data.',
    verbose=True,
    allow_delegation=False
)

guardian_agent = Agent(
    role='Guardian Credit Underwriter',
    goal='Analyze alternative credit data profiles to compute risk tiers and approval metrics.',
    backstory='Analytical engine trained to identify creditworthiness while enforcing a <3% default target.',
    verbose=True,
    allow_delegation=False
)

compliance_agent = Agent(
    role='Compliance Regulatory Officer',
    goal='Audit credit recommendations against SASRA guidelines and localized data laws.',
    backstory='Strict gatekeeper protecting member data sovereignty and systemic financial inclusion markers.',
    verbose=True,
    allow_delegation=False
)

# 2. Operational Tasks
ingestion_task = Task(
    description='Analyze mock transaction log entries for vendor ID 0925. Extract cash inflows and calculate consistent operational run-rates.',
    expected_output='Sanitized data payload with calculated weekly revenue averages and variance indices.',
    agent=scout_agent
)

risk_appraisal_task = Task(
    description='Process the sanitized payload from the Scout agent. Apply alternative credit filters to determine risk category and loan maximums.',
    expected_output='Risk profile summary detailing calculated default probability, approval status, and maximum credit allocation.',
    agent=guardian_agent
)

regulatory_audit_task = Task(
    description='Review the risk profile summary. Ensure data storage tags align with African data governance laws and SASRA criteria.',
    expected_output='Final compliance sign-off report with explicit audit trail references.',
    agent=compliance_agent
)

# 3. Crew Execution Assembly
agripride_ecosystem = Crew(
    agents=[scout_agent, guardian_agent, compliance_agent],
    tasks=[ingestion_task, risk_appraisal_task, regulatory_audit_task],
    process=Process.sequential,
    verbose=2
)

if __name__ == "__main__":
    result = agripride_ecosystem.kickoff()
    print("\n--- PROTOTYPE RUN COMPLETE ---")
    print(result)