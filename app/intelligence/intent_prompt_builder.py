from app.intelligence.tool_schema import ToolSchema


def build_prompt(
    tool_name: str,
    user_text: str,
    schema: ToolSchema,
) -> str:

    params = []

    for p in schema.parameters:

        line = f"{p.name}: {p.type}"

        if p.description:
            line += f" - {p.description}"

        if p.enum:
            line += f" [{', '.join(p.enum)}]"

        params.append(line)

    return f"""
You are a tool intent extractor.

Tool:
{tool_name}

Description:
{schema.description}

Parameters:
{chr(10).join(params)}

User Request:
{user_text}

Return ONLY valid JSON.

Do not include explanations.
Do not include markdown.
Do not wrap the JSON in code fences.
Unknown values should be omitted.
"""
