"""Tests for image entities."""

import pytest
from homeassistant.components.image import DOMAIN as IMAGE_DOMAIN
from homeassistant.core import HomeAssistant
import homeassistant.helpers.entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.hikvision_next.const import DOMAIN


SNAPSHOT_ENTITIES = [
    "image.ds_7608nxi_i0_0p_s0000000000ccrrj00000000wcvu_101_snapshot",
    "image.ds_7608nxi_i0_0p_s0000000000ccrrj00000000wcvu_201_snapshot",
    "image.ds_7608nxi_i0_0p_s0000000000ccrrj00000000wcvu_301_snapshot",
]


@pytest.mark.parametrize("init_integration", ["DS-7608NXI-I2"], indirect=True)
async def test_snapshot_entities_use_image_domain(
    hass: HomeAssistant, init_integration: MockConfigEntry
) -> None:
    """Snapshot entities must be registered by the image platform."""
    entity_registry = er.async_get(hass)

    assert sorted(hass.states.async_entity_ids(IMAGE_DOMAIN)) == SNAPSHOT_ENTITIES
    assert not [entity_id for entity_id in hass.states.async_entity_ids("camera") if entity_id.endswith("_snapshot")]

    for entity_id in SNAPSHOT_ENTITIES:
        entity = entity_registry.async_get(entity_id)
        assert entity
        assert entity.platform == DOMAIN
