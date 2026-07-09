def route_claim(data):

    mandatory_fields = [
        "Policy Number",
        "Policyholder Name",
        "Effective Dates",
        "Date",
        "Time",
        "Location",
        "Description",
        "Claimant",
        "Asset Type",
        "Asset ID",
        "Estimated Damage",
        "Claim Type",
        "Attachments",
        "Initial Estimate"
    ]

    missing = []

    for field in mandatory_fields:
        if field not in data or data[field] in ["", None]:
            missing.append(field)

    route = "Normal Processing"
    reason = "All required information is available."

    description = str(data.get("Description", "")).lower()
    claim_type = str(data.get("Claim Type", "")).lower()

    try:
        damage = float(str(data.get("Estimated Damage", "0")).replace(",", "").replace("₹", ""))
    except:
        damage = 0

    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        route = "Investigation Flag"
        reason = "Description contains suspicious keywords."

    elif len(missing) > 0:
        route = "Manual Review"
        reason = "Mandatory fields are missing."

    elif claim_type == "injury":
        route = "Specialist Queue"
        reason = "Claim type is injury."

    elif damage < 25000:
        route = "Fast-track"
        reason = "Estimated damage is below ₹25,000."

    return {
        "extractedFields": data,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason
    }