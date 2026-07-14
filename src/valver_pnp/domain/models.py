from __future__ import annotations

from typing import Any
from uuid import uuid4

from valver_pnp.domain.enums import (
    ComponentType,
    NozzleStatus,
    Polarity,
    RecognitionMode,
    Side,
    SourceFormat,
)
from valver_pnp.geometry.rotation import normalize_rotation
from valver_pnp.utils.modeling import Field, ValverBaseModel


class Origin(ValverBaseModel):
    source_x: float = 0.0
    source_y: float = 0.0
    x_mm: float = 0.0
    y_mm: float = 0.0


class Panelization(ValverBaseModel):
    rows: int = 1
    columns: int = 1
    pitch_x_mm: float = 0.0
    pitch_y_mm: float = 0.0
    enabled: bool = False


class CandidateGeometry(ValverBaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    bounding_box: tuple[float, float, float, float]
    center: tuple[float, float]
    width: float
    height: float
    area: float
    orientation: float = 0.0
    layer_name: str | None = None
    source_type: str = "vector"
    confidence: float = 0.0


class PlacementComponent(ValverBaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    designator: str = "U?"
    component_type: ComponentType = ComponentType.CUSTOM
    manufacturer: str = ""
    manufacturer_part_number: str = ""
    value: str = ""
    footprint: str = ""
    package_width_mm: float | None = None
    package_length_mm: float | None = None
    package_height_mm: float | None = None
    x_mm: float = 0.0
    y_mm: float = 0.0
    rotation_deg: float = 0.0
    side: Side = Side.TOP
    polarity: Polarity = Polarity.NOT_APPLICABLE
    cathode_direction: str = ""
    feeder: str = ""
    feeder_type: str = ""
    tape_width_mm: float | None = None
    tape_pitch_mm: float | None = None
    component_pitch_mm: float | None = None
    nozzle: str = ""
    nozzle_status: NozzleStatus = NozzleStatus.REQUIRES_TEST
    pick_height_mm: float | None = None
    place_height_mm: float | None = None
    mount_speed_percent: int | None = None
    recognition_mode: RecognitionMode = RecognitionMode.NONE
    enabled: bool = True
    source_geometry_id: str | None = None
    confidence: float = 1.0
    notes: str = ""

    def model_post_init(self, __context: Any) -> None:
        self.rotation_deg = normalize_rotation(float(self.rotation_deg))


class ComponentLibraryEntry(ValverBaseModel):
    id: str
    name: str
    manufacturer: str = ""
    manufacturer_part_number: str = ""
    aliases: list[str] = Field(default_factory=list)
    component_type: ComponentType = ComponentType.CUSTOM
    value: str = ""
    footprint: str = ""
    package_width_mm: float | None = None
    package_length_mm: float | None = None
    package_height_mm: float | None = None
    polarity_required: bool = False
    polarity_marker: str = ""
    tape_width_mm: float | None = None
    tape_pitch_mm: float | None = None
    component_pitch_mm: float | None = None
    pocket_width_mm: float | None = None
    pocket_height_mm: float | None = None
    reel_quantity: int | None = None
    default_nozzle: str = ""
    alternative_nozzles: list[str] = Field(default_factory=list)
    nozzle_status: NozzleStatus = NozzleStatus.REQUIRES_TEST
    nozzle_validation_required: bool = True
    default_recognition_mode: RecognitionMode = RecognitionMode.NONE
    default_mount_speed_percent: int | None = None
    default_pick_height_mm: float | None = None
    default_place_height_mm: float | None = None
    datasheet_filename: str = ""
    notes: str = ""
    warnings: list[str] = Field(default_factory=list)

    def to_component(self, designator: str, x_mm: float, y_mm: float) -> PlacementComponent:
        return PlacementComponent(
            designator=designator,
            component_type=self.component_type,
            manufacturer=self.manufacturer,
            manufacturer_part_number=self.manufacturer_part_number,
            value="" if self.value == "editable" else self.value,
            footprint=self.footprint,
            package_width_mm=self.package_width_mm,
            package_length_mm=self.package_length_mm,
            package_height_mm=self.package_height_mm,
            x_mm=x_mm,
            y_mm=y_mm,
            polarity=Polarity.ANODE_CATHODE if self.polarity_required else Polarity.NOT_APPLICABLE,
            tape_width_mm=self.tape_width_mm,
            tape_pitch_mm=self.tape_pitch_mm,
            component_pitch_mm=self.component_pitch_mm,
            nozzle=self.default_nozzle,
            nozzle_status=self.nozzle_status,
            pick_height_mm=self.default_pick_height_mm,
            place_height_mm=self.default_place_height_mm,
            mount_speed_percent=self.default_mount_speed_percent,
            recognition_mode=self.default_recognition_mode,
            notes="\n".join([self.notes, *self.warnings]).strip(),
        )


class Project(ValverBaseModel):
    name: str = "VALVER PnP Project"
    source_file: str | None = None
    source_format: SourceFormat | None = None
    page_number: int = 0
    units: str = "mm"
    scale: tuple[float, float] = (1.0, 1.0)
    origin: Origin = Field(default_factory=Origin)
    invert_y: bool = True
    board_width: float | None = None
    board_height: float | None = None
    components: list[PlacementComponent] = Field(default_factory=list)
    panelization: Panelization = Field(default_factory=Panelization)
    metadata: dict[str, Any] = Field(default_factory=dict)
