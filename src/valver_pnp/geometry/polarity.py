from valver_pnp.domain.enums import ComponentType, Polarity


def default_polarity_for(component_type: ComponentType) -> Polarity:
    if component_type in {ComponentType.LED_TOP_VIEW, ComponentType.LED_SIDE_VIEW, ComponentType.DIODE}:
        return Polarity.ANODE_CATHODE
    if component_type == ComponentType.IC:
        return Polarity.PIN_1
    return Polarity.NOT_APPLICABLE
