
"""
SortSmart - Waste Classification Engine

Classifies waste and provides disposal guidance
using material, item name, condition and AI hazard flag.
"""


def get_disposal_guidance(
    material,
    condition,
    is_hazardous,
    item_name=""
):
    """
    Return a waste category, collection method and guidance.
    """

    material = str(material or "").strip().lower()
    condition = str(condition or "unknown").strip().lower()
    item_name = str(item_name or "").strip().lower()

    # Identify special waste by its name as well as material.
    battery_keywords = [
        "battery", "batteries", "lithium-ion",
        "alkaline", "rechargeable"
    ]

    electronic_keywords = [
        "mobile phone", "laptop", "computer",
        "charger", "circuit board", "electronic",
        "earphone", "keyboard", "mouse"
    ]

    item_is_battery = any(
        word in item_name for word in battery_keywords
    )

    item_is_electronic = any(
        word in item_name for word in electronic_keywords
    )

    # 1. Batteries: always recommend separate collection.
    if item_is_battery:
        return {
            "category": "Battery Waste - Special Collection",
            "bin": "Authorized battery collection or recycling point",
            "guidance": (
                "Keep batteries separate from ordinary household waste. "
                "Use an authorized battery collection facility or "
                "battery take-back program. Do not puncture, burn, "
                "crush or dismantle batteries."
            )
        }

    # 2. Electronic waste
    if item_is_electronic:
        return {
            "category": "Electronic Waste (E-Waste)",
            "bin": "Authorized e-waste collection facility",
            "guidance": (
                "Keep electronic waste separate from household waste. "
                "Use an authorized e-waste collection or recycling "
                "facility. Remove personal data from devices before "
                "handing them over."
            )
        }

    # 3. Other AI-identified hazardous waste
    if is_hazardous is True:
        return {
            "category": "Hazardous Waste",
            "bin": "Separate hazardous waste collection",
            "guidance": (
                "Keep this item separate from ordinary household waste. "
                "Follow local hazardous-waste collection instructions "
                "and use an authorized collection facility."
            )
        }

    # 4. Mixed waste - sorting required
    if condition == "mixed":
        return {
            "category": "Mixed Waste - Sorting Required",
            "bin": "Separate waste for sorting",
            "guidance": (
                "This item appears to contain mixed materials or "
                "multiple waste types. Separate plastic, paper, metal, "
                "glass and organic waste where possible. Identify "
                "hazardous and electronic items separately. Do not "
                "place the entire mixture directly into a recycling bin."
            )
        }

    # 5. Organic waste
    if any(word in material for word in [
        "organic", "food", "biodegradable", "compost"
    ]):
        return {
            "category": "Organic Waste",
            "bin": "Wet waste / Organic waste bin",
            "guidance": (
                "Separate food and biodegradable waste from dry waste. "
                "Compost suitable organic material where facilities "
                "are available."
            )
        }

    # 6. Plastic waste
    elif "plastic" in material:
        if condition == "clean":
            guidance = (
                "Empty and clean the plastic item where practical. "
                "Keep it dry and send it to an accepted plastic "
                "recycling collection point."
            )
        else:
            guidance = (
                "Check whether the plastic can be cleaned. Keep it "
                "separate and follow local plastic recycling rules. "
                "Contaminated plastic may not be accepted for recycling."
            )

        return {
            "category": "Plastic Waste - Potentially Recyclable",
            "bin": "Dry waste / Plastic recycling collection",
            "guidance": guidance
        }

    # 7. Paper and cardboard
    elif any(word in material for word in [
        "paper", "cardboard", "carton"
    ]):
        return {
            "category": "Paper Waste - Potentially Recyclable",
            "bin": "Dry waste / Paper recycling collection",
            "guidance": (
                "Keep paper and cardboard clean and dry. "
                "Separate heavily contaminated or wet paper "
                "according to local collection rules."
            )
        }

    # 8. Glass
    elif "glass" in material:
        return {
            "category": "Glass Waste - Potentially Recyclable",
            "bin": "Glass recycling collection",
            "guidance": (
                "Separate glass from other waste. Handle broken "
                "glass carefully using protective equipment and "
                "follow local glass collection instructions."
            )
        }

    # 9. Metal
    elif any(word in material for word in [
        "metal", "aluminium", "aluminum", "steel", "iron"
    ]):
        return {
            "category": "Metal Waste - Potentially Recyclable",
            "bin": "Dry waste / Metal recycling collection",
            "guidance": (
                "Separate metal items from other waste. Keep them "
                "clean where practical and send them to an accepted "
                "metal recycling collection point."
            )
        }

    # 10. Unknown or unsupported material
    return {
        "category": "Unclassified Waste",
        "bin": "Separate waste and verify locally",
        "guidance": (
            "The material could not be confidently matched to a "
            "disposal category. Keep it separate and check with "
            "your local waste collection authority before disposal."
        )
    }
