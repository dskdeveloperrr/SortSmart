
def get_disposal_guidance(material, condition, is_hazardous):

    material = material.lower()
    condition = condition.lower()

    if is_hazardous:
        return {
            "category": "Hazardous Waste",
            "bin": "Separate hazardous waste collection",
            "guidance": "Keep separate and use an authorized collection facility."
        }

    if any(word in material for word in ["battery", "electronic", "e-waste"]):
        return {
            "category": "E-Waste",
            "bin": "E-waste collection point",
            "guidance": "Do not put electronic waste in regular bins. Use an authorized e-waste collection point."
        }

    if any(word in material for word in ["food", "organic", "vegetable", "fruit"]):
        return {
            "category": "Wet / Organic Waste",
            "bin": "Wet waste bin",
            "guidance": "Keep organic waste separate for composting or appropriate organic waste processing."
        }

    if condition in ["dirty", "mixed"]:
        return {
            "category": "Residual / Contaminated Waste",
            "bin": "Check local waste collection rules",
            "guidance": "Contaminated materials may not be accepted for recycling. Check local disposal guidance."
        }

    recyclable_materials = [
        "paper", "cardboard", "plastic",
        "glass", "metal", "aluminium", "aluminum"
    ]

    if any(word in material for word in recyclable_materials):
        return {
            "category": "Potentially Recyclable Dry Waste",
            "bin": "Dry recyclable waste collection",
            "guidance": "Keep clean and dry. Confirm that your local recycling service accepts this material."
        }

    return {
        "category": "Needs Further Identification",
        "bin": "Check local waste collection rules",
        "guidance": "Material could not be confidently matched to a disposal category."
    }
