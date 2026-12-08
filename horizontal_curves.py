"""Simple circular horizontal-curve design calculations.

Distances and stations use feet for ``units="us"`` and metres for
``units="metric"``. Speeds use mph and km/h, respectively. Superelevation
and side-friction factors are dimensionless decimals.
"""

from dataclasses import dataclass
from math import cos, pi, sin, tan
from typing import Literal

Units = Literal["us", "metric"]


@dataclass(frozen=True)
class CurveGeometry:
    radius: float
    delta_degrees: float
    tangent: float
    length: float
    middle_ordinate: float
    external_distance: float
    pc_station: float
    pt_station: float


@dataclass(frozen=True)
class SightDistanceCheck:
    required_clearance: float
    available_clearance: float
    passes: bool


def _positive(value: float, name: str) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")


def minimum_radius(
    design_speed: float,
    superelevation: float,
    side_friction: float,
    units: Units = "us",
) -> float:
    """Return minimum curve radius from design speed, e, and side friction.

    Uses R = V² / (15(e + f)) for mph/feet and
    R = V² / (127(e + f)) for km/h/metres. The applicable design side-friction
    factor must be supplied by the user; it is not inferred from a standard.
    """
    _positive(design_speed, "design_speed")
    if superelevation < 0:
        raise ValueError("superelevation cannot be negative")
    if side_friction <= 0:
        raise ValueError("side_friction must be greater than zero")
    if units not in ("us", "metric"):
        raise ValueError("units must be 'us' or 'metric'")
    divisor = 15 if units == "us" else 127
    return design_speed**2 / (divisor * (superelevation + side_friction))


def horizontal_curve(radius: float, delta_degrees: float, pi_station: float) -> CurveGeometry:
    """Calculate simple-curve elements and PC/PT stations from PI station.

    ``pi_station`` is a numeric distance along the alignment in the same units
    as ``radius`` (for example, 12500 ft or 3810 m), not formatted stationing.
    """
    _positive(radius, "radius")
    if not 0 < delta_degrees < 180:
        raise ValueError("delta_degrees must be between 0 and 180 (exclusive)")

    half_angle = delta_degrees * pi / 360
    tangent = radius * tan(half_angle)
    length = radius * (delta_degrees * pi / 180)
    middle_ordinate = radius * (1 - cos(half_angle))
    external_distance = radius * (1 / cos(half_angle) - 1)
    pc_station = pi_station - tangent
    pt_station = pc_station + length

    return CurveGeometry(
        radius=radius,
        delta_degrees=delta_degrees,
        tangent=tangent,
        length=length,
        middle_ordinate=middle_ordinate,
        external_distance=external_distance,
        pc_station=pc_station,
        pt_station=pt_station,
    )


def required_sight_clearance(radius: float, curve_length: float, sight_distance: float) -> float:
    """Return the middle-ordinate clearance needed for a sight distance.

    Implements the horizontal-curve sightline offset. If sight distance S is
    no greater than curve length L, M = R(1 - cos(S/(2R))). For S > L, the
    standard extended-curve expression is used. Inputs must use consistent
    distance units (feet or metres).
    """
    _positive(radius, "radius")
    _positive(curve_length, "curve_length")
    _positive(sight_distance, "sight_distance")

    if sight_distance <= curve_length:
        return radius * (1 - cos(sight_distance / (2 * radius)))

    half_curve_angle = curve_length / (2 * radius)
    return (
        radius * (1 - cos(half_curve_angle))
        + (sight_distance - curve_length) / 2 * sin(half_curve_angle)
    )


def check_sight_distance(
    radius: float,
    curve_length: float,
    sight_distance: float,
    available_clearance: float,
) -> SightDistanceCheck:
    """Check whether available inside clearance meets the required offset."""
    if available_clearance < 0:
        raise ValueError("available_clearance cannot be negative")
    required = required_sight_clearance(radius, curve_length, sight_distance)
    return SightDistanceCheck(
        required_clearance=required,
        available_clearance=available_clearance,
        passes=available_clearance >= required,
    )
