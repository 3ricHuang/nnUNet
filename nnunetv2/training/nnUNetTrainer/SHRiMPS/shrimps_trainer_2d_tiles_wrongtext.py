"""
Registration shim for the SHRiMPS train-time wrong-text ablation trainer.

This file makes the class `SHRiMPSTrainer2DTilesWrongText` discoverable by the
`nnUNetv2_train` CLI via the `-tr SHRiMPSTrainer2DTilesWrongText` argument.

The actual implementation lives in:
    shrimps_core.trainers.shrimps_trainer_2d_tiles_wrongtext
"""

try:
    from shrimps_core.trainers.shrimps_trainer_2d_tiles_wrongtext import (
        SHRiMPSTrainer2DTilesWrongText,
    )
except ImportError as e:
    raise ImportError(
        "Failed to import SHRiMPSTrainer2DTilesWrongText from "
        "`shrimps_core.trainers.shrimps_trainer_2d_tiles_wrongtext`. "
        "Make sure the SHRiMPS project root is on PYTHONPATH "
        "and that `shrimps_core` is importable."
    ) from e


__all__ = ["SHRiMPSTrainer2DTilesWrongText"]