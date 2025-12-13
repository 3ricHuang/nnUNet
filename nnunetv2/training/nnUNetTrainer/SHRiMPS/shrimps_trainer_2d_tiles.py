"""
Registration shim for the custom SHRiMPS trainer.

This file makes the class `SHRiMPSTrainer2DTiles` discoverable by the
`nnUNetv2_train` CLI via the `-tr SHRiMPSTrainer2DTiles` argument.

The actual implementation lives in:
    shrimps_core.trainers.shrimps_trainer_2d_tiles
"""

try:
    from shrimps_core.trainers.shrimps_trainer_2d_tiles import (
        SHRiMPSTrainer2DTiles,
    )
except ImportError as e:
    raise ImportError(
        "Failed to import SHRiMPSTrainer2DTiles from "
        "`shrimps_core.trainers.shrimps_trainer_2d_tiles`. "
        "Make sure the SHRiMPS project root is on PYTHONPATH "
        "and that `shrimps_core` is importable."
    ) from e


__all__ = ["SHRiMPSTrainer2DTiles"]
