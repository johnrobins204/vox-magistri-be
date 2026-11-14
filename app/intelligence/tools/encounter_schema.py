from app.intelligence.tool_schema import (
    ToolSchema,
    ParameterSpec,
)

TOOL_SCHEMA = ToolSchema(
    name="encounter",
    description="Generate a random encounter",

    parameters=[
        ParameterSpec(
            name="level",
            type="int",
            minimum=1,
            maximum=20,
        ),

        ParameterSpec(
            name="region",
            type="string",
        ),

        ParameterSpec(
            name="difficulty",
            type="string",
        ),

        ParameterSpec(
            name="theme",
            type="string",
        ),

        ParameterSpec(
            name="family",
            type="string",
        ),

        ParameterSpec(
            name="role",
            type="string",
        ),
    ],
)
