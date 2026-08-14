from agent.core import run_agent


while True:


    question = input(
        "\n用户:"
    )


    if question == "exit":
        break


    answer = run_agent(question)


    print(
        "\nAgent:",
        answer
    )