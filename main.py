import anthropic
from dotenv import load_dotenv
load_dotenv()

def load_instructions(name: str) -> str:
    """Returns an agent's system prompt: the shared instructions, then the agent's own markdown file"""

    with open(name) as f:
        text = f.read()
    return text


def call_model(user_prompt: str, system_prompt: str, model: str) -> str:
    """Function to call Claude.

    Args:
        user_prompt:
        model:

    Returns:
        Answer.
    """
    client = anthropic.Anthropic()

    response = client.messages.create(
        model=model,
        max_tokens=8192,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}]
    )

    return "\n".join(block.text for block in response.content if block.type == "text")



# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    SYSTEM = load_instructions("prompts/shared.md")
    answer = call_model('What time is it?', SYSTEM, model='claude-haiku-5-5')
    print(answer)
