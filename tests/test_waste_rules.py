
import pytest

from utils.waste_rules import get_disposal_guidance


def test_plastic_waste():
    result = get_disposal_guidance("plastic", "clean", False)

    assert result["category"] == "Potentially Recyclable Dry Waste"
    assert result["bin"] == "Dry recyclable waste collection"


def test_organic_waste():
    result = get_disposal_guidance("organic", "clean", False)

    assert result["category"] == "Wet / Organic Waste"
    assert result["bin"] == "Wet waste bin"


def test_hazardous_waste():
    result = get_disposal_guidance("metal", "dirty", True)

    assert result["category"] == "Hazardous Waste"
    assert result["bin"] == "Separate hazardous waste collection"


def test_e_waste():
    result = get_disposal_guidance("electronic waste", "clean", False)

    assert result["category"] == "E-Waste"
    assert result["bin"] == "E-waste collection point"


def test_dirty_material():
    result = get_disposal_guidance("plastic", "dirty", False)

    assert result["category"] == "Residual / Contaminated Waste"


def test_unknown_material():
    result = get_disposal_guidance("unknown material", "clean", False)

    assert result["category"] == "Needs Further Identification"
