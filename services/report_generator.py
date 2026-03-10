def generate_markdown_report(topic: str, report: str):

    formatted = f"# AI Research Report\n\n"
    formatted += f"## Topic\n{topic}\n\n"
    formatted += f"## Findings\n{report}"

    return formatted