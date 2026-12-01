import streamlit as st
import pandas as pd
import time
import os

# Create a folder called data in the main project folder
DATA_FOLDER = "data"
if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)

# Define CSV file paths for each part of the usability testing
CONSENT_CSV = os.path.join(DATA_FOLDER, "consent_data.csv")
DEMOGRAPHIC_CSV = os.path.join(DATA_FOLDER, "demographic_data.csv")
TASK_CSV = os.path.join(DATA_FOLDER, "task_data.csv")
EXIT_CSV = os.path.join(DATA_FOLDER, "exit_data.csv")


def save_to_csv(data_dict, csv_file):
    # Convert dict to DataFrame with a single row
    df_new = pd.DataFrame([data_dict])
    if not os.path.isfile(csv_file):
        # If CSV doesn't exist, write with headers
        df_new.to_csv(csv_file, mode='w', header=True, index=False)
    else:
        # Else, we need to append without writing the header!
        df_new.to_csv(csv_file, mode='a', header=False, index=False)


def load_from_csv(csv_file):
    if os.path.isfile(csv_file):
        return pd.read_csv(csv_file)
    else:
        return pd.DataFrame()


def main():

    consent_given = False
    name = ""
    age = ""
    occupation = ""
    familiarity = ""
    satisfaction = 0
    difficulty = 0
    open_feedback = ""

    st.title("Usability Testing Tool")

    home, consent, demographics, tasks, exit, report = st.tabs(
        ["Home", "Consent", "Demographics", "Task", "Exit Questionnaire", "Report"])

    with home:
        st.header("Introduction")
        st.write("""
        Welcome to the Usability Testing Tool for the Medical Report Generator. 
        The goal of this app is to gain and record user feedback regarding the application and it's objective, such as: 
        - Creating a Medical Report
        - Navigation Usability
        - Adding Multiple Injuries and Generation of the Medical Report

        In this app, you will:
        1. Provide consent for data collection.
        2. Fill out a short demographic questionnaire.
        3. Perform a specific task (or tasks).
        4. Answer an exit questionnaire about your experience.
        5. View a summary report (for demonstration purposes).
        """)

    with consent:
        st.header("Consent Form")

        # TODO: Create your consent form and a variable called consent_given
        consent_name_placeholder = "__________"
        consent_name = st.text_input(f"Enter your name, or gamer tag:", placeholder= "Name",)

        container1 = st.container(border = True)
        container1.write(f"I, {consent_name if consent_name.strip() else consent_name_placeholder}, consent to the use of the information collected\n"
                         f"during the experiment for the interviewer's written report. I understand that my name \
                         and personal information will not be released or distributed for commercial use.\
                         It will only be used for the purpose of the Medical Roleplay Report Generator.")

        consent_given = st.checkbox("I acknowledge and agree to the above")

        if st.button("Submit Consent"):

            if not consent_given:
                st.warning("You must agree to the consent terms before proceeding.")
            elif not consent_name.strip():
                st.warning("Please enter a name above before proceeding.")
            else:
                # Save the consent acceptance time
                data_dict = {
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "consent_given": consent_given
                }
                save_to_csv(data_dict, CONSENT_CSV)

                st.markdown(f":green[Your form has been submitted].")



    with demographics:
        st.header("Demographic Questionnaire")

        name = st.text_input("Name:", placeholder= "Enter Name")
        age = st.number_input("Age:", placeholder= "Enter your age", min_value= 18, value=None, step=1    )
        occupation = st.text_input("Occupation:", placeholder= "Enter Occupation")
        familiarity = st.selectbox("Select your familiarity level with this type of app:", ["Not Familiar", "Somewhat Familiar", "Very Familiar"], index = None)


        with st.form("demographic_form"):
            # TODO: Create the demographic form
            submitted = st.form_submit_button("Submit Demographics")
            if submitted:
                if not name.strip():
                    st.warning("Please enter a name above before proceeding.")
                if age is None:
                    st.warning("Please enter an age above before proceeding.")
                if not occupation.strip():
                    st.warning("Please enter an occupation above before proceeding.")
                if familiarity is None:
                    st.warning("Please select your familiarity level above before proceeding.")
                else:
                    st.success("Demographic Form Submitted")

                    data_dict = {
                        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                        "name": name,
                        "age": age,
                        "occupation": occupation,
                        "familiarity": familiarity
                    }
                    save_to_csv(data_dict, DEMOGRAPHIC_CSV)

    with tasks:
        st.header("Task Page")

        st.write("Please select a task and record your experience completing it.")

        # For this template, we assume there's only one task, in project 3, we will have to include the actual tasks
        selected_task = st.selectbox("Select Task", ["Task 1: Report Generation", "Task 2: Navigation Utilizing the Sidebar", "Task 3: Generate a Multiple Injury Report"], index= None, placeholder= "Select a Task to Complete...")

        if selected_task == "Task 1: Report Generation":
            st.write(f":blue[Task Description: Utilize the Report Generation feature to create a report with one basic injury, a pre-treatment, and post-treatment section.]")
        if selected_task == "Task 2: Navigation Utilizing the Sidebar":
            st.write(f":blue[Task Description: Navigate through the each section of the app utilizing the sidebar, and note any feedback you may have with it!]")
        if selected_task == "Task 3: Generate a Multiple Injury Report":
            st.write(f":blue[Task Description: Utilize the Report Generation feature to create a report which includes 2 or more injuries. They may be of the same or different injury types.]")

        if selected_task == "Task 1: Report Generation" or selected_task == "Task 3: Generate a Multiple Injury Report":
            # Track success, completion time, etc.
            start_button = st.button("Start Task Timer")
            if start_button:
                st.session_state["start_time"] = time.time()
                st.markdown(":green[Start Time has been recorded, and the clock has started.]")

            stop_button = st.button("Stop Task Timer")
            if stop_button and "start_time" in st.session_state:
                duration = time.time() - st.session_state["start_time"]
                st.session_state["task_duration"] = duration
                st.markdown(f":green[Timer has been stopped, duration recorded (in seconds): {duration}.2f]")


        success = st.radio("Was the task completed successfully?", ["Yes", "No", "Partial"], index = None)
        if success == "Yes":
            st.markdown(f":green[Option 'Yes' has been recorded]")
        elif success == "No":
            st.markdown(f":green[Option 'No' has been recorded]")
        elif success == "Partial":
            st.markdown(f":green[Option 'Partial' has been recorded]")

        st.markdown(f":blue[If you found any issues, or have any suggestions regarding the task you've just tested, please list them above. Otherwise, leave it blank.]")
        notes = st.text_area("Observer Notes", key="notes", label_visibility='collapsed')

        if notes.strip() != "":
            st.markdown(f":green[Feedback has been recorded]")

        if st.button("Save Task Results"):
            duration_val = st.session_state.get("task_duration", None)
            st.success("Task Form has been submitted")

            data_dict = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "task_name": selected_task,
                "success": success,
                "duration_seconds": duration_val if duration_val else "",
                "notes": notes
            }
            save_to_csv(data_dict, TASK_CSV)

            # Reset any stored time in session_state if you'd like
            if "start_time" in st.session_state:
                del st.session_state["start_time"]
            if "task_duration" in st.session_state:
                del st.session_state["task_duration"]

    with exit:
        st.header("Exit Questionnaire")

        if "submitted_exit_tasks" not in st.session_state:
            st.session_state["submitted_exit_tasks"] = []

        already_submitted = (
                selected_task in st.session_state["submitted_exit_tasks"]
        )

        if selected_task is None:
            st.info("Please select a task on the Task page first.")

        elif already_submitted:
            st.success("Your exit questionnaire was submitted successfully!")

        else:
            # TODO: likert scale or other way to have an exit questionnaire
            satisfaction = st.slider(
                "Overall Satisfaction (1 - Very Low | 5 - Very High)",
                1, 5, 1
            )

            difficulty = st.slider(
                "Overall Difficulty (1 - Very Low | 5 - Very High)",
                1, 5, 1
            )

            if selected_task == "Task 1: Report Generation":
                # Question 1
                st.write(
                    "Does the report generate with the proper organization "
                    "you'd like it to for 'on the go' common injuries, "
                    "and/or mass casualties? If no, please explain why not!"
                )
                formatting_feedback = st.text_area(
                    "Enter your feedback:",
                    label_visibility="collapsed",
                    height="content",
                    key="format_feedback"
                )

                if formatting_feedback.strip():
                    st.success("Feedback recorded!")

                # Question 2
                st.write(
                    "Does the report have enough customizable options for "
                    "an injury (thread, suture type, etc), or too many? "
                    "Please explain why or why not!"
                )
                customization_feedback = st.text_area(
                    "Enter your feedback:",
                    label_visibility="collapsed",
                    height="content",
                    key="customization_feedback"
                )

                if customization_feedback.strip():
                    st.success("Feedback recorded!")

            elif selected_task == "Task 2: Navigation Utilizing the Sidebar":
                # Question 1
                st.write(
                    "Did you find the sidebar appropriate and easy to use "
                    "for the app? Why or why not?"
                )
                sidebar_feedback = st.text_area(
                    "Enter your feedback:",
                    label_visibility="collapsed",
                    height="content",
                    key="sidebar_feedback"
                )

                if sidebar_feedback.strip():
                    st.success("Feedback recorded!")

                # Question 2
                st.write(
                    "Was the sidebar visually appealing? "
                    "If not, how could it be improved?"
                )
                sidebar_visuals_feedback = st.text_area(
                    "Enter your feedback:",
                    label_visibility="collapsed",
                    height="content",
                    key="visuals_feedback"
                )

                if sidebar_visuals_feedback.strip():
                    st.success("Feedback recorded!")

            elif selected_task == "Task 3: Generate a Multiple Injury Report":
                # Question 1
                st.write("How many injuries did the report contain?")
                injuries_amount = st.number_input(
                    "Number of injuries:",
                    value=None,
                    min_value=1,
                    max_value=5,
                    step=1,
                    placeholder="Enter a number between 1 and 5",
                    label_visibility="collapsed"
                )

                # Question 2
                st.write(
                    "Does the report generate with the proper organization "
                    "you'd like it to for 'on the go' common injuries, "
                    "and/or mass casualties? If no, please explain why not!"
                )
                more_formatting_feedback = st.text_area(
                    "Enter your feedback:",
                    label_visibility="collapsed",
                    height="content",
                    key="more_formatting_feedback"
                )

                if more_formatting_feedback.strip():
                    st.success("Feedback recorded!")

                # Question 3
                st.write(
                    "Does the report have enough customizable options for "
                    "an injury (thread, suture type, etc), or too many? "
                    "Please explain why or why not!"
                )
                more_customization_feedback = st.text_area(
                    "Enter your feedback:",
                    label_visibility="collapsed",
                    height="content",
                    key="more_customization_feedback"
                )

                if more_customization_feedback.strip():
                    st.success("Feedback recorded!")

            open_feedback = st.text_area(
                "Additional Feedback or Comments:",
                key="open_feedback",
                help="Enter 'None' if you have no additional feedback."
            )

            if open_feedback.strip():
                st.success("Feedback recorded!")

            all_answered = (
                    satisfaction is not None
                    and difficulty is not None
                    and open_feedback.strip() != ""
            )

            if selected_task == "Task 1: Report Generation":
                all_answered = (
                        all_answered
                        and formatting_feedback.strip() != ""
                        and customization_feedback.strip() != ""
                )

            elif selected_task == "Task 2: Navigation Utilizing the Sidebar":
                all_answered = (
                        all_answered
                        and sidebar_feedback.strip() != ""
                        and sidebar_visuals_feedback.strip() != ""
                )

            elif selected_task == "Task 3: Generate a Multiple Injury Report":
                all_answered = (
                        all_answered
                        and injuries_amount is not None
                        and more_formatting_feedback.strip() != ""
                        and more_customization_feedback.strip() != ""
                )

            else:
                all_answered = False

            # Submit
            with st.form("exit_form", enter_to_submit=False):
                submitted_exit = st.form_submit_button(
                    "Submit Exit Questionnaire",
                    key="submit_exit",
                    disabled=not all_answered
                )

            if submitted_exit and all_answered:
                data_dict = {
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "name": name,
                    "consent_name": consent_name,
                    "task_name": selected_task,
                    "satisfaction": satisfaction,
                    "difficulty": difficulty,
                    "open_feedback": open_feedback
                }

                if selected_task == "Task 1: Report Generation":
                    data_dict["formatting_feedback"] = formatting_feedback
                    data_dict["customization_feedback"] = customization_feedback

                elif selected_task == "Task 2: Navigation Utilizing the Sidebar":
                    data_dict["sidebar_feedback"] = sidebar_feedback
                    data_dict["sidebar_visuals_feedback"] = sidebar_visuals_feedback

                elif selected_task == "Task 3: Generate a Multiple Injury Report":
                    data_dict["injuries_amount"] = injuries_amount
                    data_dict["more_formatting_feedback"] = more_formatting_feedback
                    data_dict["more_customization_feedback"] = more_customization_feedback

                try:
                    save_to_csv(data_dict, EXIT_CSV)
                except OSError as error:
                    st.error(f"Could not save your answers: {error}")
                else:
                    st.session_state["submitted_exit_tasks"].append(
                        selected_task
                    )
                    st.rerun()






    with report:
        st.header("Usability Report - Aggregated Results")

        st.write("**Consent Data**")
        consent_df = load_from_csv(CONSENT_CSV)
        if not consent_df.empty:
            st.dataframe(consent_df)
        else:
            st.info("No consent data available yet.")

        st.write("**Demographic Data**")
        demographic_df = load_from_csv(DEMOGRAPHIC_CSV)
        if not demographic_df.empty:
            st.dataframe(demographic_df)
        else:
            st.info("No demographic data available yet.")

        st.write("**Task Performance Data**")
        task_df = load_from_csv(TASK_CSV)
        if not task_df.empty:
            st.dataframe(task_df)
        else:
            st.info("No task data available yet.")

        st.write("**Exit Questionnaire Data**")
        exit_df = load_from_csv(EXIT_CSV)
        if not exit_df.empty:
            st.dataframe(exit_df)
        else:
            st.info("No exit questionnaire data available yet.")

        # Example of aggregated stats (for demonstration only)
        if not exit_df.empty:
            st.subheader("Exit Questionnaire Averages")
            avg_satisfaction = exit_df["satisfaction"].mean()
            avg_difficulty = exit_df["difficulty"].mean()
            st.write(f"**Average Satisfaction**: {avg_satisfaction:.2f}")
            st.write(f"**Average Difficulty**: {avg_difficulty:.2f}")


if __name__ == "__main__":
    main()