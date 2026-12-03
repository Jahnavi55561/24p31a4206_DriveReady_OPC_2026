
from uuid import uuid4

from langgraph.types import Command
from graph import graph


def run_aegisflow():
    print("\n====================================")
    print("       AEGISFLOW AI SECURITY")
    print("====================================")

    user_task = input("\nEnter your task: ")
    action = input("Enter action (read_file/send_email/delete_file): ")
    sensitivity = input("Data sensitivity (public/sensitive/confidential): ")
    destination = input("Destination (internal/external): ")

    config = {
        "configurable": {
            "thread_id": str(uuid4())
        }
    }

    initial_state = {
        "user_task": user_task,
        "action": action,
        "data_sensitivity": sensitivity,
        "destination": destination
    }

    try:
        result = graph.invoke(initial_state, config=config)

        # Check whether human approval is required
        if graph.get_state(config).interrupts:
            print("\n[HUMAN APPROVAL REQUIRED]")
            print("Action:", action)
            print("Reason:", result.get("reason", "Approval required."))

            answer = input("\nOwner approval (yes/no): ")

            result = graph.invoke(
                Command(resume=answer),
                config=config
            )

        print("\n========== AEGISFLOW RESULT ==========")
        print("Decision:", result.get("decision"))
        print("Reason:", result.get("reason"))
        print("Result:", result.get("result"))
        print("======================================")

    except Exception as error:
        print("\nWorkflow error:", error)


if __name__ == "__main__":
    run_aegisflow()
