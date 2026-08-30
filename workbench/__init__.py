"""WorkBench: an LLM tool-use evaluation benchmark."""

from pathlib import Path

# The package carries one ground truth snapshot, and this names which one
GROUND_TRUTH_VERSION = "v2"

# The sandbox and the ground truth ship inside the package, so nothing depends on the
# working directory
DATA_DIR = Path(__file__).parent / "data"
