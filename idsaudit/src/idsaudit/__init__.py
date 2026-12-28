"""idsaudit: five screening checks for intrusion-detection datasets and evaluation protocols."""
from .audit import run_audit, CHECKS
from .checks import Config

__version__ = "0.1.0"
__all__ = ["run_audit", "CHECKS", "Config", "__version__"]
