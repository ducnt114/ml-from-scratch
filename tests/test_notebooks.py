from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

REPO_ROOT = Path(__file__).resolve().parent.parent
LESSON_NOTEBOOKS = sorted(REPO_ROOT.glob("*/lessons/*.ipynb"))


def test_at_least_one_lesson_notebook_is_collected():
    assert LESSON_NOTEBOOKS


@pytest.mark.parametrize(
    "notebook_path",
    LESSON_NOTEBOOKS,
    ids=lambda path: str(path.relative_to(REPO_ROOT)),
)
def test_lesson_notebook_runs_top_to_bottom(notebook_path):
    notebook = nbformat.read(notebook_path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=120,
        kernel_name="python3",
        resources={"metadata": {"path": str(notebook_path.parent)}},
    )
    client.execute()
