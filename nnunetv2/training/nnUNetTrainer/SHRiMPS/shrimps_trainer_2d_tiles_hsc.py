"""
Registration shim for `SHRiMPSTrainer2DTilesHSC`.

This makes the HSC trainer discoverable by:
    nnUNetv2_train ... -tr SHRiMPSTrainer2DTilesHSC
"""

try:
    from shrimps_core.trainers.shrimps_trainer_2d_tiles_hsc import SHRiMPSTrainer2DTilesHSC
except ImportError as e:
    raise ImportError(
        "Failed to import SHRiMPSTrainer2DTilesHSC from "
        "`shrimps_core.trainers.shrimps_trainer_2d_tiles_hsc`. "
        "Make sure the SHRiMPS project root is on PYTHONPATH."
    ) from e


__all__ = ["SHRiMPSTrainer2DTilesHSC"]
