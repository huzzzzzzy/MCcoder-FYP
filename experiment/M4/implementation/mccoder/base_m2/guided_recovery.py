"""Mandatory independent post-review for guided legacy and current M2 runs."""
from types import SimpleNamespace

from .semantic_review.integration import attach_review


def execute_guided_task(experiment, prepared, **execution_kwargs):
    """Generate/continue with the supplied engine, then ensure semantic review.

    A frozen pre-promotion engine gets the missing hook here. A current common
    M2 engine reuses its just-recorded review, avoiding a second model call.
    The review sees only the task, final code and actual build/run evidence.
    """
    result, codereturn = experiment.execute_prepared_eval_task(prepared, **execution_kwargs)
    reviewer = SimpleNamespace(spec=experiment.spec,
        review_client_factory=getattr(experiment, "review_client_factory", None))
    return attach_review(reviewer, prepared, result, codereturn)
