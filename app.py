import streamlit as st
import pandas as pd

from database import (
    initialize_database,
    save_profile,
    load_profile,
    save_opportunities,
    load_opportunities,
    save_application,
    load_applications,
    update_application_status
)

from data.opportunities import get_sample_opportunities

from discovery_agent import discover_opportunities

from matching_agent import rank_opportunities

from eligibility_agent import check_eligibility

from checklist_agent import generate_checklist


# ==================================
# 1. APPLICATION CONFIGURATION
# ==================================

st.set_page_config(

    page_title="Opportunity Hunter AI",

    page_icon="🎯",

    layout="wide"

)


# ==================================
# 2. INITIALIZE DATABASE
# ==================================

initialize_database()


# Add sample data if database is empty

if not load_opportunities():

    save_opportunities(
        get_sample_opportunities()
    )


# ==================================
# 3. SESSION STATE
# ==================================

if "profile" not in st.session_state:

    st.session_state.profile = load_profile()


if "checklist" not in st.session_state:

    st.session_state.checklist = None


if "selected_opportunity" not in st.session_state:

    st.session_state.selected_opportunity = None


if "discovery_message" not in st.session_state:

    st.session_state.discovery_message = ""


# ==================================
# 4. DEMO PROFILE
# ==================================

def load_demo_profile():

    profile = {

        "name": "Demo Student",

        "degree": "B.Tech",

        "year": "3rd Year",

        "skills": "Python, Machine Learning, SQL",

        "interests": [
            "Hackathons",
            "AI/ML",
            "Internships"
        ],

        "location": "Bengaluru"

    }

    save_profile(profile)

    st.session_state.profile = profile


# ==================================
# 5. SIDEBAR
# ==================================

st.sidebar.title("🎯 Opportunity Hunter AI")

st.sidebar.caption(
    "Your personal opportunity discovery assistant"
)

page = st.sidebar.radio(

    "Navigation",

    [

        "Home",

        "Student Profile",

        "Discover Opportunities",

        "AI Matches",

        "Eligibility Checker",

        "Application Checklist",

        "Application Tracker"

    ]

)


profile = st.session_state.profile


# ==================================
# 6. HOME PAGE
# ==================================

if page == "Home":

    st.title("🎯 Opportunity Hunter AI")

    st.subheader(
        "Never miss an opportunity again!"
    )

    st.write(

        "Discover hackathons, internships, scholarships "

        "and competitions personalized to your profile."

    )

    opportunities = load_opportunities()

    applications = load_applications()

    col1, col2, col3 = st.columns(3)

    col1.metric(

        "Opportunities",

        len(opportunities)

    )

    col2.metric(

        "Saved Applications",

        len(applications)

    )

    col3.metric(

        "Student Profile",

        "Ready" if profile else "Not Created"

    )

    st.divider()

    if profile:

        st.success(
            f"Welcome, {profile['name']}!"
        )

        st.write(
            "**Your interests:** "
            + ", ".join(profile["interests"])
        )

    else:

        st.info(
            "Create a student profile or use our demo profile."
        )

        if st.button(
            "Try Demo Student Profile",
            type="primary"
        ):

            load_demo_profile()

            st.rerun()

    st.subheader("What can this agent do?")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            - 🔍 Discover opportunities
            - 🧠 Match opportunities using AI
            - ✅ Check eligibility
            """
        )

    with col2:

        st.markdown(
            """
            - 📋 Generate application checklists
            - 📅 Track deadlines
            - 📊 Track applications
            """
        )

    st.warning(
        "Some records are demo data. Always verify an opportunity "
        "on its official website before applying."
    )


# ==================================
# 7. STUDENT PROFILE PAGE
# ==================================

elif page == "Student Profile":

    st.title("👨‍🎓 Student Profile")

    st.write(
        "Create your profile to receive personalized opportunities."
    )

    current = profile or {}

    degrees = [

        "B.Tech",

        "B.E.",

        "BCA",

        "MCA",

        "M.Tech",

        "B.Sc",

        "Other"

    ]

    years = [

        "1st Year",

        "2nd Year",

        "3rd Year",

        "4th Year",

        "Postgraduate",

        "Other"

    ]

    interest_options = [

        "Hackathons",

        "AI/ML",

        "Internships",

        "Scholarships",

        "Competitions",

        "Web Development",

        "Research",

        "Cloud Computing",

        "Cybersecurity",

        "Data Science"

    ]

    with st.form("profile_form"):

        name = st.text_input(

            "Student Name",

            value=current.get("name", "")

        )

        degree = st.selectbox(

            "Degree",

            degrees,

            index=degrees.index(
                current["degree"]
            ) if current.get("degree") in degrees else 0

        )

        year = st.selectbox(

            "Academic Year",

            years,

            index=years.index(
                current["year"]
            ) if current.get("year") in years else 0

        )

        skills = st.text_input(

            "Skills",

            value=current.get("skills", ""),

            placeholder="Python, SQL, Machine Learning"

        )

        interests = st.multiselect(

            "Interests",

            interest_options,

            default=[
                x for x in current.get("interests", [])
                if x in interest_options
            ]

        )

        location = st.text_input(

            "Location",

            value=current.get("location", ""),

            placeholder="Bengaluru"

        )

        submitted = st.form_submit_button(
            "Save Profile"
        )

    if submitted:

        if not name.strip() or not skills.strip() or not interests:

            st.error(
                "Enter your name, skills and at least one interest."
            )

        else:

            new_profile = {

                "name": name.strip(),

                "degree": degree,

                "year": year,

                "skills": skills.strip(),

                "interests": interests,

                "location": location.strip()

            }

            save_profile(new_profile)

            st.session_state.profile = new_profile

            st.success(
                "Student profile saved successfully!"
            )

            st.rerun()

    if st.button("Use Demo Student Profile"):

        load_demo_profile()

        st.rerun()


# ==================================
# 8. DISCOVERY AGENT PAGE
# ==================================

elif page == "Discover Opportunities":

    st.title("🔍 Opportunity Discovery Agent")

    st.write(

        "Search external RSS sources for student opportunities."

    )

    if st.button(
        "Discover New Opportunities",
        type="primary"
    ):

        with st.spinner(
            "Searching RSS sources..."
        ):

            new_opportunities = discover_opportunities()

            if new_opportunities:

                save_opportunities(
                    new_opportunities
                )

                st.session_state.discovery_message = (

                    f"Discovered {len(new_opportunities)} RSS entries."

                )

            else:

                st.session_state.discovery_message = (

                    "No new entries found. Check your internet connection "

                    "or try again later."

                )

    if st.session_state.discovery_message:

        st.info(
            st.session_state.discovery_message
        )

    opportunities = load_opportunities()

    st.subheader(
        "Available Opportunity Records"
    )

    if opportunities:

        df = pd.DataFrame(opportunities)

        st.dataframe(

            df[
                [
                    "title",

                    "category",

                    "location",

                    "deadline",

                    "source"

                ]
            ],

            use_container_width=True,

            hide_index=True

        )

    else:

        st.info("No opportunities available yet.")


# ==================================
# 9. AI MATCHING PAGE
# ==================================

elif page == "AI Matches":

    st.title("🧠 AI Opportunity Matching Agent")

    if not profile:

        st.warning(
            "Create a profile or load the demo profile first."
        )

        if st.button("Load Demo Profile"):

            load_demo_profile()

            st.rerun()

    else:

        opportunities = load_opportunities()

        if not opportunities:

            st.info(
                "Discover opportunities first."
            )

        else:

            results = rank_opportunities(

                profile,

                opportunities

            )

            min_score = st.slider(

                "Minimum match score",

                min_value=0,

                max_value=100,

                value=0

            )

            for result in results:

                item = result["opportunity"]

                score = result["score"]

                if score < min_score:

                    continue

                with st.container(border=True):

                    col1, col2 = st.columns([3, 1])

                    with col1:

                        st.subheader(
                            item["title"]
                        )

                        st.write(
                            item["description"]
                        )

                        st.write(
                            "**Category:** " + item["category"]
                        )

                        st.write(
                            "**Location:** " + item["location"]
                        )

                        st.write(
                            "**Skills:** " + ", ".join(item["skills"])
                        )

                        st.write(
                            "**Why this matched:** "
                            + result["explanation"]
                        )

                        st.write(
                            "**Deadline:** "
                            + (
                                item["deadline"]
                                if item["deadline"]
                                else "Not available"
                            )
                        )

                        st.caption(
                            f"Source: {item['source']}"
                        )

                        st.link_button(
                            "Open Opportunity",
                            item["url"]
                        )

                    with col2:

                        st.metric(
                            "AI Match Score",
                            f"{score}%"
                        )

                        st.progress(
                            max(0, min(score, 100)) / 100
                        )

                        if st.button(

                            "Check Eligibility",

                            key=f"eligibility_{item['id']}"

                        ):

                            eligibility = check_eligibility(
                                profile,
                                item
                            )

                            st.session_state[
                                f"eligibility_result_{item['id']}"
                            ] = eligibility

                        eligibility_result = st.session_state.get(
                            f"eligibility_result_{item['id']}"
                        )

                        # if eligibility_result:

                        #     st.write(
                        #         eligibility_result["status"]
                        #     )
                        if eligibility_result:

                            st.write(
                                "**Eligibility:** "
                                + eligibility_result["status"]
                            )

                            for reason in eligibility_result["reasons"]:

                                st.write("• " + reason)

                        if st.button(

                            "Save Opportunity",

                            key=f"save_{item['id']}"

                        ):

                            save_application(item)

                            st.success("Opportunity saved!")

                        if st.button(

                            "Generate Checklist",

                            key=f"checklist_{item['id']}"

                        ):

                            st.session_state.selected_opportunity = item

                            st.session_state.checklist = generate_checklist(
                                item
                            )

                            st.success(
                                "Checklist generated! Open Application Checklist."
                            )


# ==================================
# 10. ELIGIBILITY CHECKER PAGE
# ==================================

elif page == "Eligibility Checker":

    st.title("✅ Eligibility Checker")

    if not profile:

        st.warning(
            "Create a student profile first."
        )

    else:

        opportunities = load_opportunities()

        if opportunities:

            names = [
                item["title"]
                for item in opportunities
            ]

            selected = st.selectbox(
                "Select an opportunity",
                names
            )

            selected_item = next(

                item for item in opportunities

                if item["title"] == selected

            )

            if st.button("Check My Eligibility"):

                result = check_eligibility(
                    profile,
                    selected_item
                )

                st.subheader(
                    result["status"]
                )

                for reason in result["reasons"]:

                    st.write("• " + reason)

        else:

            st.info(
                "No opportunities available."
            )


# ==================================
# 11. APPLICATION CHECKLIST PAGE
# ==================================

elif page == "Application Checklist":

    st.title("📋 Application Checklist")

    item = st.session_state.selected_opportunity

    if item:

        st.subheader(
            item["title"]
        )

        tasks = st.session_state.checklist or generate_checklist(item)

        completed = 0

        for index, task in enumerate(tasks):

            done = st.checkbox(

                task,

                key=f"task_{item['id']}_{index}"

            )

            if done:

                completed += 1

        st.progress(
            completed / len(tasks)
        )

        st.write(
            f"Completed {completed} out of {len(tasks)} tasks."
        )

    else:

        st.info(
            "Go to AI Matches and generate a checklist first."
        )


# ==================================
# 12. APPLICATION TRACKER PAGE
# ==================================

# ==================================
# 12. APPLICATION TRACKER PAGE
# ==================================

elif page == "Application Tracker":

    st.title("📅 Application Tracker")

    st.write(
        "Manage and track all your saved opportunities."
    )

    applications = load_applications()

    if not applications:

        st.info("No saved opportunities yet.")

        st.write(
            "Visit AI Matches and click Save Opportunity."
        )

    else:

        # Dashboard summary

        total = len(applications)

        applied = sum(
            1 for app in applications
            if app["status"] == "Applied"
        )

        preparing = sum(
            1 for app in applications
            if app["status"] == "Preparing"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Saved", total)

        col2.metric("Preparing", preparing)

        col3.metric("Applied", applied)

        st.divider()

        statuses = [
            "Saved",
            "Preparing",
            "Applied",
            "Completed",
            "Not pursuing"
        ]

        # Display saved opportunities

        for application in applications:

            opportunity_id = application["opportunity_id"]

            with st.container(border=True):

                st.subheader(application["title"])

                st.write(
                    "Deadline: "
                    + (
                        application["deadline"]
                        if application["deadline"]
                        else "Not available"
                    )
                )

                current_status = application["status"]

                new_status = st.selectbox(

                    "Application Status",

                    statuses,

                    index=(
                        statuses.index(current_status)
                        if current_status in statuses
                        else 0
                    ),

                    key=f"status_{opportunity_id}"

                )

                if new_status != current_status:

                    update_application_status(
                        opportunity_id,
                        new_status
                    )

                    st.success(
                        "Application status updated!"
                    )

                    st.rerun()

                if application["url"]:

                    st.link_button(
                        "Open Opportunity",
                        application["url"]
                    )


# elif page == "Application Tracker":

#     st.title("📅 Application Tracker")

#     applications = load_applications()

#     if not applications:

#         st.info(
#             "No saved opportunities yet."
#         )

#         st.write(
#             "Visit AI Matches and save an opportunity."
#         )

#     else:

#         for application in applications:

#             with st.container(border=True):

#                 st.subheader(
#                     application["title"]
#                 )

#                 st.write(
#                     "Deadline: "
#                     + (
#                         application["deadline"]
#                         if application["deadline"]
#                         else "Not available"
#                     )
#                 )

#                 statuses = [

#                     "Saved",

#                     "Preparing",

#                     "Applied",

#                     "Completed",

#                     "Not pursuing"

#                 ]

#                 current_status = application["status"]

#                 new_status = st.selectbox(

#                     "Application Status",

#                     statuses,

#                     index=statuses.index(current_status),

#                     key=f"status_{application['id']}"

#                 )

#                 if new_status != current_status:

#                     update_application_status(

#                         application["id"],

#                         new_status

#                     )

#                     st.success(
#                         "Application status updated."
#                     )

#                 st.link_button(
#                     "Open Opportunity",
#                     application["url"]
#                 )


# ==================================
# 13. FOOTER
# ==================================

st.divider()

st.caption(

    "Opportunity Hunter AI | Built with Python, "

    "Streamlit, SQLite and Scikit-learn"

)