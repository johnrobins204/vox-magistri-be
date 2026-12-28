from app.intelligence.workflows import WorkflowExecutor, resolve_workflow


class WorkflowInference:
    def submit_workflow(self, submission, *, message_id=None, role=None, request_options=None):
        assert submission.workflow == "adjudication_narration"
        committed = []
        result = WorkflowExecutor(self).execute(
            resolve_workflow(submission),
            submission,
            commit=committed.append,
        )
        assert committed == [result]
        return committed[0]
