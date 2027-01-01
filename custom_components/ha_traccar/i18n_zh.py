"""中文显示名称映射（仅影响 friendly_name / 设备名，不改变 entity_id）。

entity_id 依旧使用 Traccar 设备名的 ASCII slug（例如 device_tracker.003），
避免中文 entity_id 被 Home Assistant 判定为非法；显示层统一用中文。
"""
from __future__ import annotations

# 按 Traccar 设备的 uniqueId 映射显示名；未命中则沿用设备原名。
DEVICE_DISPLAY_NAMES: dict[str, str] = {
    "003": "缤越新",
}

# position.attributes 字段 -> 中文显示名；未命中则沿用原始 key。
ATTRIBUTE_DISPLAY_NAMES: dict[str, str] = {
    # Traccar 通用 / 里程计时
    "batteryLevel": "电池电量",
    "battery": "电池电量",
    "Distance": "行驶距离(米)",
    "distance": "本次距离(米)",
    "totalDistance": "总里程(米)",
    "Hours": "累计工时",
    "hours": "累计工时",
    "odometer": "里程表",
    "Ignition": "点火状态",
    "ignition": "点火状态",
    "Motion": "运动状态",
    "motion": "运动状态",
    "blocked": "锁定状态",
    "alarm": "告警",
    "status": "状态",
    "sat": "卫星数",
    "satellites": "卫星数",
    "hdop": "水平精度(HDOP)",
    "pdop": "位置精度(PDOP)",
    "course": "航向",
    "power": "电源",
    "charge": "充电状态",
    "fuel": "油量",
    "fuelLevel": "油量百分比",
    "rpm": "转速",
    "temp": "温度",
    "temperature": "温度",
    "adc1": "模拟输入1",
    "adc2": "模拟输入2",
    "in1": "输入1",
    "in2": "输入2",
    "in3": "输入3",
    "in4": "输入4",
    "out1": "输出1",
    "out2": "输出2",
    "out3": "输出3",
    "out4": "输出4",
    # VehicleTraccar APK 上报的车况属性
    "acc_state": "ACC电源档位",
    "brake_fault": "刹车故障",
    "car_time": "车机时间",
    "clock_skew": "时钟偏差",
    "engine_state": "发动机状态",
    "esc_fault": "ESC故障",
    "fuel_low": "低油量告警",
    "hvac": "空调状态",
    "oil_press": "机油压力告警",
    "range_km": "剩余续航",
    "tpms": "胎压告警",
    "win_lf": "左前车窗",
    "win_lr": "左后车窗",
    "win_rf": "右前车窗",
    "win_rr": "右后车窗",
    "stale_groups": "残留帧提示",
    "can_speed": "CAN车速",
    "win_act": "四窗动作",
    "win_act_txt": "四窗动作说明",
    "daynight": "日夜模式",
    "dvr": "行车记录仪",
}


def device_display_name(device: dict) -> str:
    """返回设备的中文显示名；未配置映射时返回 Traccar 原名。"""
    for key in (device.get("uniqueId"), device.get("name")):
        if key and key in DEVICE_DISPLAY_NAMES:
            return DEVICE_DISPLAY_NAMES[key]
    return device.get("name") or device.get("uniqueId") or ""


def attribute_display_name(key: str) -> str:
    """返回属性字段的中文显示名；未配置映射时返回原始 key。"""
    return ATTRIBUTE_DISPLAY_NAMES.get(key, key)
