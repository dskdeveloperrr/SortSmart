
from utils.waste_classifier import get_disposal_guidance


def test_mixed_plastic_waste():
    result = get_disposal_guidance(
        material="plastic",
        condition="mixed",
        is_hazardous=False,
        item_name="mixed plastic waste heap"
    )

    assert result["category"] == "Mixed Waste - Sorting Required"
    assert result["bin"] == "Separate waste for sorting"

