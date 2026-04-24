from client import A2AClient


def main():
    with A2AClient("https://echo-a2a-agent-d2ewh7hzkq-uc.a.run.app") as client:
        card = client.fetch_agent_card()
        print("Agent name:", card.get("name"))

        skills = client.get_skills()
        print("Skills:", [skill.get("name") for skill in skills])

        response = client.send_task("Hello from the client!")
        print("Response:", client.extract_text(response))


if __name__ == "__main__":
    main()