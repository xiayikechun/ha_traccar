"""Helper functions for the ha_traccar integration."""
from __future__ import annotations

from pytraccar import DeviceModel, GeofenceModel


def get_device(device_id: int, devices: list[DeviceModel]) -> DeviceModel | None:
    """Return the device."""
    return next((dev for dev in devices if dev["id"] == device_id), None)


def get_first_geofence(
    geofences: list[GeofenceModel],
    target: list[int],
) -> GeofenceModel | None:
    """Return the first matching geofence."""
    return next((gf for gf in geofences if gf["id"] in target), None)


def get_geofences(
    geofences: list[GeofenceModel],
    target: list[int],
) -> list[GeofenceModel]:
    """Return all matching geofences."""
    if not target:
        return []
    return [gf for gf in geofences if gf["id"] in target]


def as_bool(value: object) -> bool:
    """安全地把 Traccar 属性转成 bool。

    兼容布尔、0/1 数值，以及 "true"/"false"、"1"/"0" 字符串。
    直接 bool("false") 会得到 True，这对其他厂商设备是隐患。
    """
    if value is None:
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        return value.strip().lower() in ("true", "1", "yes", "on")
    return bool(value)