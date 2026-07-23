"""
Registration shim for the custom SHRiMPS trainers.

This file makes the legacy, v2 semantic, and matched image-only classes discoverable by
the `nnUNetv2_train` CLI.

The actual implementation lives in:
    shrimps_core.trainers.shrimps_trainer_2d_tiles
"""

try:
    from shrimps_core.trainers.shrimps_trainer_2d_tiles import (
        SHRiMPSTrainer2DTiles,
    )
    from shrimps_core.trainers.shrimps_trainers_v2 import (
        SHRiMPSImageOnlyTrainer2DTiles,
        SHRiMPSTrainer2DTilesV2,
    )
    from shrimps_core.trainers.shrimps_trainers_v4 import (
        SHRiMPSTrainer2DTilesV4,
        SHRiMPSTrainer2DTilesV41,
    )
except ImportError as e:
    raise ImportError(
        "Failed to import the SHRiMPS trainer implementations. "
        "Make sure the SHRiMPS project root is on PYTHONPATH "
        "and that `shrimps_core` is importable."
    ) from e


__all__ = [
    "SHRiMPSTrainer2DTiles",
    "SHRiMPSTrainer2DTilesV2",
    "SHRiMPSTrainer2DTilesV4",
    "SHRiMPSTrainer2DTilesV41",
    "SHRiMPSImageOnlyTrainer2DTiles",
]
