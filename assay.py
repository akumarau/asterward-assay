"""Compatibility script and import surface for Asterward Assay.

New callers can import assay_core directly. Internal patches belong
to their owning modules; see docs/MODULES.md.
"""

from assay_core.api import *
from assay_core.api import __all__, legacy_attribute


def __getattr__(name: str):
    return legacy_attribute(name)


if __name__ == "__main__":
    raise SystemExit(main())
