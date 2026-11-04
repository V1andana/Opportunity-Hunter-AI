# def check_eligibility(profile, opportunity):

#     reasons = []

#     eligibility = opportunity.get(
#         "eligibility", "Not specified"
#     ).lower()

#     degree = profile.get("degree", "").lower()

#     year = profile.get("year", "").lower()

#     # Check degree requirements

#     if "b.tech" in eligibility and degree != "b.tech":

#         reasons.append(
#             "This listing specifies B.Tech students."
#         )

#     elif "undergraduate" in eligibility:

#         if year == "postgraduate":

#             reasons.append(
#                 "This listing specifies undergraduate students."
#             )

#     elif "college students" in eligibility:

#         if year == "postgraduate":

#             reasons.append(
#                 "Confirm whether postgraduate students are accepted."
#             )

#     if reasons:

#         return {

#             "status": "Potentially not eligible",

#             "reasons": reasons

#         }

#     # Missing eligibility information

#     if eligibility in [
#         "not specified",
#         "",
#         "unknown"
#     ]:

#         return {

#             "status": "Needs verification",

#             "reasons": [
#                 "Eligibility requirements were not available.",
#                 "Check the official opportunity website."
#             ]

#         }

#     return {

#         "status": "Potential match - verify official rules",

#         "reasons": [
#             "No mismatch was found in the basic information checked.",
#             "Verify all official requirements before applying."
#         ]

#     }

def check_eligibility(profile, opportunity):

    reasons = []
    warnings = []
    mismatches = []

    eligibility = str(
        opportunity.get("eligibility", "Not specified")
    ).lower()

    degree = str(
        profile.get("degree", "")
    ).lower().strip()

    year = str(
        profile.get("year", "")
    ).lower().strip()

    # 1. Check whether eligibility information exists

    if eligibility in ["not specified", "", "unknown"]:

        return {
            "status": "Needs verification",
            "reasons": [
                "Eligibility requirements are not available.",
                "Check the official opportunity website."
            ]
        }

    # 2. Check B.Tech requirement

    if "b.tech" in eligibility or "btech" in eligibility:

        accepted_degrees = ["b.tech", "btech"]

        if degree not in accepted_degrees:

            mismatches.append(
                "This opportunity specifies B.Tech students, "
                "but your selected degree is " + degree.upper() + "."
            )

        else:

            reasons.append(
                "Your degree matches the B.Tech requirement."
            )

    # 3. Check undergraduate requirement

    if "undergraduate" in eligibility:

        if year == "postgraduate":

            mismatches.append(
                "This opportunity specifies undergraduate "
                "students, but your profile indicates postgraduate."
            )

        else:

            reasons.append(
                "Your academic level appears consistent "
                "with the undergraduate requirement."
            )

    # 4. Check postgraduate requirement

    if "postgraduate" in eligibility:

        if year != "postgraduate":

            mismatches.append(
                "This opportunity specifies postgraduate students."
            )

        else:

            reasons.append(
                "Your academic level matches the postgraduate requirement."
            )

    # 5. Check college student requirement

    if "college students" in eligibility:

        if year == "postgraduate":

            warnings.append(
                "Confirm whether postgraduate students are accepted."
            )

        else:

            reasons.append(
                "Your profile indicates a college student."
            )

    # 6. Build final result

    if mismatches:

        return {
            "status": "Potentially not eligible",
            "reasons": mismatches + warnings
        }

    if not reasons:

        reasons.append(
            "No specific eligibility rule could be evaluated."
        )

    reasons.extend(warnings)

    reasons.append(
        "Other requirements such as CGPA, age, branch, "
        "and graduation year may need verification."
    )

    reasons.append(
        "Confirm the complete eligibility criteria "
        "on the official opportunity website."
    )

    return {
        "status": "Potential match - verify official rules",
        "reasons": reasons
    }
