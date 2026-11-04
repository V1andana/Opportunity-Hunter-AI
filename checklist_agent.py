# def generate_checklist(opportunity):

#     category = opportunity.get(
#         "category", ""
#     ).lower()

#     tasks = [

#         "Read the official opportunity details",

#         "Verify eligibility requirements",

#         "Check the application deadline",

#         "Prepare your resume",

#         "Collect required documents",

#         "Complete the application form",

#         "Review your application",

#         "Submit the application before the deadline"

#     ]

#     if category == "hackathon":

#         tasks.insert(

#             4,

#             "Prepare a project idea and check team requirements"

#         )

#     elif category == "internship":

#         tasks.insert(

#             4,

#             "Prepare technical interview topics and project examples"

#         )

#     elif category == "scholarship":

#         tasks.insert(

#             4,

#             "Check academic, income and supporting documents"

#         )

#     elif category == "competition":

#         tasks.insert(

#             4,

#             "Read competition rules and judging criteria"

#         )

#     return tasks

def generate_checklist(opportunity):
    """
    Generate an application checklist based on the opportunity category.
    """

    # Get and normalize the category
    category = str(opportunity.get("category", "")).lower().strip()

    # Common tasks required for every opportunity
    tasks = [
        "Read the official opportunity description",
        "Visit the official application website",
        "Verify degree, year and other eligibility requirements",
        "Confirm the application deadline",
        "Check whether individual or team participation is required",
        "Prepare an updated resume",
        "Collect required academic and supporting documents",
        "Check the application instructions and required format",
        "Complete all required application fields",
        "Review the information before submission",
        "Submit the application before the deadline",
        "Save the application confirmation or reference number"
    ]

    # Category-specific tasks
    if "hackathon" in category:
        category_tasks = [
            "Understand the hackathon theme and problem statement",
            "Check team size and team formation rules",
            "Brainstorm and finalize a project idea",
            "Identify the technologies needed for the project",
            "Prepare a project proposal or abstract",
            "Review submission and demonstration requirements"
        ]

    elif "internship" in category:
        category_tasks = [
            "Review the internship role and responsibilities",
            "Check required technical and non-technical skills",
            "Prepare relevant project descriptions",
            "Prepare a cover letter if required",
            "Review common interview topics for the role",
            "Check internship duration and work arrangement"
        ]

    elif "scholarship" in category:
        category_tasks = [
            "Check academic performance requirements",
            "Verify income criteria if applicable",
            "Collect marksheets and academic certificates",
            "Collect income or other supporting certificates if required",
            "Prepare a scholarship statement or essay if required"
        ]

    elif "competition" in category:
        category_tasks = [
            "Read the competition rules and judging criteria",
            "Understand the problem statement or competition theme",
            "Check individual or team participation rules",
            "Prepare the required project, solution or submission",
            "Review the submission format and evaluation process"
        ]

    else:
        category_tasks = [
            "Understand the opportunity requirements",
            "Check the selection process",
            "Prepare any category-specific documents requested"
        ]

    # Add category-specific tasks after the common tasks
    tasks.extend(category_tasks)

    # Remove duplicates while preserving task order
    unique_tasks = list(dict.fromkeys(tasks))

    return unique_tasks
