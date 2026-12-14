import importlib.util

import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--solutions",
        action="store_true",
        default=False,
        help="Chấm lời giải mẫu trong solutions/ thay vì bài làm trong exercises/",
    )


@pytest.fixture
def load_exercise(request):
    source_dir = "solutions" if request.config.getoption("--solutions") else "exercises"
    stage_dir = request.path.parent.parent

    def load(module_name):
        module_path = stage_dir / source_dir / f"{module_name}.py"
        spec = importlib.util.spec_from_file_location(f"{source_dir}.{module_name}", module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    return load
