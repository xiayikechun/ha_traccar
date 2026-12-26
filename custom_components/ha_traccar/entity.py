"""Base entity for ha_traccar."""
from __future__ import annotations

from pytraccar import DeviceModel, GeofenceModel, PositionModel

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import TraccarServerCoordinator
from .i18n_zh import device_display_name


class TraccarServerEntity(CoordinatorEntity[TraccarServerCoordinator]):
    """Base entity for ha_traccar."""

    _attr_has_entity_name = False

    def __init__(
        self,
        coordinator: TraccarServerCoordinator,
        device: DeviceModel,
    ) -> None:
        """Initialize the ha_traccar entity."""
        super().__init__(coordinator)
        self.device_id = device["id"]
        self._display_name = device_display_name(device)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, device["uniqueId"])},
            model=device["model"],
            name=self._display_name,
        )
        self._device_id = device["uniqueId"]
        # entity_id 生成继续使用 Traccar 原始设备名（ASCII slug，保持合法与稳定）
        self._device_name = device["name"]

    @property
    def available(self) -> bool:
        """Return True if entity is available."""
        return bool(self.coordinator.data and self.device_id in self.coordinator.data)

    @property
    def traccar_device(self) -> DeviceModel:
        """Return the device."""
        return self.coordinator.data[self.device_id]["device"]

    @property
    def traccar_geofence(self) -> GeofenceModel | None:
        """Return the first geofence (or None)."""
        return self.coordinator.data[self.device_id]["geofence"]

    @property
    def traccar_geofences(self) -> list[GeofenceModel]:
        """Return all current geofences."""
        return self.coordinator.data[self.device_id].get("geofences", [])

    @property
    def traccar_position(self) -> PositionModel:
        """Return the position."""
        return self.coordinator.data[self.device_id]["position"]

    async def async_added_to_hass(self) -> None:
        """Entity added to hass."""
        self.async_on_remove(
            async_dispatcher_connect(
                self.hass,
                f"{DOMAIN}_{self.device_id}",
                self.async_write_ha_state,
            )
        )
        await super().async_added_to_hass()