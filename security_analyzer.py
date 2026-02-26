import os
from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()
CODE_FILES = [
    "app_main.py",
    "auth.py",
    "db.py",
    "utils.py",
    "config.py",
]

SYSTEM_PROMPT = """
You are an expert application security reviewer.
Analyze the given Python application code across multiple files.

Goals:
- Identify security risks following basic application security principles
  (authentication, authorization, data validation, secrets management, logging, error handling, secure storage, OWASP Top 10–style risks).
- Produce:
  1) A single overall security risk score from 0 to 100
     (0 = no risk, 100 = extremely high risk).
  2) A short textual verdict summarizing why.
  3) A per-file bullet list of the main issues.

Return ONLY valid JSON in this format:
{
  "overall_score": <number>,
  "verdict": "<short text>",
  "files": [
    {
      "name": "<filename>",
      "issues": ["issue 1", "issue 2"]
    }
  ]
}
"""

def load_files():
    contents = []
    for path in CODE_FILES:
        try:
            with open(path, "r", encoding="utf-8") as f:
                contents.append(
                    f"----- FILE: {path} -----\n{f.read()}\n"
                )
        except FileNotFoundError:
            contents.append(f"----- FILE: {path} (missing) -----\n")
    return "\n".join(contents)

def call_claude_haiku_45(code_bundle: str) -> str:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY not set in environment.")

    client = Anthropic(api_key=api_key)

    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=800,
        temperature=0,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": code_bundle,
                    }
                ],
            }
        ],
    )
    # Haiku returns a list of content blocks; first should be text
    return message.content[0].text  # JSON string
    # Pattern adapted from official Claude Haiku 4.5 Python examples.[web:14][web:15]

def main():
    code_bundle = load_files()
    print("Sending code bundle to Claude Haiku 4.5 for security review...")
    json_result = call_claude_haiku_45(code_bundle)
    print("\n=== Raw JSON result ===")
    print(json_result)
    # Optionally: parse JSON and pretty-print
    try:
        import json
        parsed = json.loads(json_result)
        print("\n=== Parsed summary ===")
        print(f"Overall score: {parsed['overall_score']}")
        print(f"Verdict: {parsed['verdict']}")
        for f in parsed.get("files", []):
            print(f"\nFile: {f['name']}")
            for issue in f.get("issues", []):
                print(f" - {issue}")
    except Exception as e:
        print("Failed to parse JSON:", e)

if __name__ == "__main__":
    main()

