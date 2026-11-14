import json

from app.intelligence.intent_prompt_builder import build_prompt


class ToolIntentResolver:

    def resolve(
        self,
        tool_name: str,
        user_text: str,
        schema,
        context,
    ):
        if schema is None:
            raise ValueError(
                f"Cannot resolve intent for tool '{tool_name}': "
                "no TOOL_SCHEMA is registered"
        )
        prompt = build_prompt(
            tool_name=tool_name,
            user_text=user_text,
            schema=schema,
        )

        raw = context["inference"].generate(prompt)

        try:
            return json.loads(raw)
        except Exception:
            return {}