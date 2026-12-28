"""Sequential ephemeral executor for registered inference workflows."""

from __future__ import annotations

import time
from collections.abc import Callable

from pydantic import BaseModel

from app.intelligence.workflows.contracts import (
    PUBLIC_WORKFLOW_ERROR,
    NormalizedWorkflowError,
    WorkflowSubmission,
    WorkflowTrace,
)
from app.intelligence.workflows.registry import RegisteredWorkflow, WorkflowProvider
from app.type_defs import InferenceRole

TraceSink = Callable[[WorkflowTrace], None]


class WorkflowCancelled(Exception):
    pass


class WorkflowExecutor:
    """Run one closed workflow and invoke its final commit only after all steps succeed."""

    def __init__(
        self,
        provider: WorkflowProvider,
        *,
        trace: TraceSink | None = None,
        emit_token: Callable[[str], None] | None = None,
    ) -> None:
        self._provider = provider
        self._trace = trace or (lambda _event: None)
        self._emit_token = emit_token or (lambda _token: None)

    def execute(
        self,
        workflow: RegisteredWorkflow,
        submission: WorkflowSubmission,
        *,
        commit: Callable[[BaseModel], None],
    ) -> BaseModel:
        current = submission.input
        workflow_output: BaseModel | None = None
        for step in workflow.steps:
            step_input = step.input_type.model_validate(current)
            for generation in range(1, step.declaration.generations + 1):
                workflow_output = self._run_generation(
                    workflow.name,
                    step,
                    step_input,
                    generation,
                )
            if workflow_output is not None:
                current = workflow_output.model_dump()
        if workflow_output is None:
            raise RuntimeError("workflow has no executable output")
        commit(workflow_output)
        return workflow_output

    def _run_generation(self, workflow_name, step, step_input, generation) -> BaseModel:
        last_error: Exception | None = None
        for attempt in range(1, step.declaration.retries + 2):
            started = time.perf_counter()
            trace_base = {
                "workflow": workflow_name,
                "step": step.declaration.name,
                "generation": generation,
                "attempt": attempt,
                "started_at": started,
            }
            self._trace(
                WorkflowTrace(**trace_base, state="running", finished_at=started, duration_ms=0)
            )
            try:
                result = step.output_type.model_validate(
                    step.run(
                        step_input,
                        self._provider,
                        self._emit_token,
                        InferenceRole(step.declaration.role),
                    )
                )
                finished = time.perf_counter()
                self._trace(
                    WorkflowTrace(
                        **trace_base,
                        state="succeeded",
                        finished_at=finished,
                        duration_ms=int((finished - started) * 1000),
                    )
                )
                return result
            except WorkflowCancelled:
                raise
            except Exception as exc:  # noqa: BLE001 - normalized workflow failure boundary
                last_error = exc
                finished = time.perf_counter()
                self._trace(
                    WorkflowTrace(
                        **trace_base,
                        state="failed",
                        finished_at=finished,
                        duration_ms=int((finished - started) * 1000),
                        error=NormalizedWorkflowError(
                            type=type(exc).__name__,
                            message=PUBLIC_WORKFLOW_ERROR,
                        ),
                    )
                )
        assert last_error is not None
        if step.fallback is not None:
            return step.output_type.model_validate(step.fallback(step_input, last_error))
        raise last_error
