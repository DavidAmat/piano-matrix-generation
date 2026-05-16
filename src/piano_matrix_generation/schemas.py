"""API payloads aligned with `MatrixScore` in piano-matrix-notation."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

NoteName = Literal[
    "Do",
    "Do#",
    "Reb",
    "Re",
    "Re#",
    "Mib",
    "Mi",
    "Fa",
    "Fa#",
    "Solb",
    "Sol",
    "Sol#",
    "Lab",
    "La",
    "La#",
    "Sib",
    "Si",
]


class MatrixScore(BaseModel):
    """Binary onset matrix plus rendering metadata for the notation app."""

    model_config = ConfigDict(populate_by_name=True)

    title: str | None = None
    tempo_bpm: float = Field(..., alias="tempoBpm")
    time_step_seconds: float = Field(..., alias="timeStepSeconds")
    rows: list[NoteName]
    matrix: list[list[int]]
    lyrics: list[str] | None = None
    key_signature: str | None = Field(None, alias="keySignature")
