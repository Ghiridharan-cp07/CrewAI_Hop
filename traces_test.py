import asyncio
from crew.hr_crew import helpdesk_crew, HR_POLICY

async def main():
    crew = helpdesk_crew.copy()

    result = await crew.kickoff_async(
        inputs={
            "question": "What is the annual leave policy?",
            "employee_context": "Not specified",
            "hr_policy": HR_POLICY,
        }
    )

    print(result.raw)

if __name__ == "__main__":
    asyncio.run(main())