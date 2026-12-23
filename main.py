from pathlib import Path

import asyncio
import anthropic
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, ResultMessage
from dotenv import load_dotenv
load_dotenv()

OUTPUT_CV_DIR = Path("data/output/tailored_cvs")
MODEL = "claude-haiku-5-5"


def load_instructions(*names: str) -> str:
    """Returns an agent's system prompt: the shared instructions, then the agent's own markdown file"""

    return "\n\n".join(Path(name).read_text() for name in names)


def call_model(user_prompt: str, system_prompt: str, model: str, effort: str = "high") -> str:
    """Function to call Claude.

    Args:
        user_prompt: The user message.
        system_prompt: The system prompt.
        model: Claude model id.
        effort: low | medium | high | xhigh | max.

    Returns:
        Answer.
    """
    client = anthropic.Anthropic()

    response = client.beta.messages.create(
        model=model,
        max_tokens=16000,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
        output_config={"effort": effort}
    )

    if response.stop_reason == "refusal":
        raise RuntimeError(f"Model refused the request: {response.stop_details}")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Response was cut off at max_tokens.")

    return "\n".join(block.text for block in response.content if block.type == "text")


def tailor_cv(cv_path: str, jd_path: str, model: str = MODEL) -> Path:
    """Tailors the CV to the job description and saves it as Markdown.

    Returns:
        Path of the tailored CV.
    """
    cv = Path(cv_path).read_text()
    jd = Path(jd_path).read_text()

    system = load_instructions("prompts/shared.md", "prompts/cv_tailor.md")
    user_prompt = (
        f"<cv>\n{cv}\n</cv>\n\n"
        f"<job_description>\n{jd}\n</job_description>\n\n"
        "Return only the tailored CV in Markdown."
    )

    tailored = call_model(user_prompt, system, model=model)

    OUTPUT_CV_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_CV_DIR / f"test_cv.md"
    out_path.write_text(tailored)
    return out_path


if __name__ == '__main__':
    path = tailor_cv("data/input/cv/resume.md", "data/input/job_descriptions/job_description.txt")
    print(f"Tailored CV saved to {path}")
