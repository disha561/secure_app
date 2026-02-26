import html

def sanitize_output(text: str) -> str:
    # very naive: only escapes HTML, no XSS filtering if rendered in browser
    return html.escape(text)

def dangerous_eval(expression: str):
    # intentional vulnerability for demo
    return eval(expression)  # never do this in real apps
