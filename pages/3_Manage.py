
import pandas as pd
import streamlit as st

from pathlib import Path
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage the data")

# Choose dataset
dataset = st.selectbox(
    "Choose a dataset",
    ["Data Science", "Cyber Security", "IT"]
)

# Select CSV file
if dataset == "Data Science":
    file_path = Path("DATA/nba_top_70_players_no_gp.csv")

elif dataset == "Cyber Security":
    file_path = Path("DATA/cybersecurity.csv")

else:
    file_path = Path("DATA/it_support.csv")


# Load selected CSV
try:
    df = pd.read_csv(file_path)

except FileNotFoundError:
    st.error(f"Dataset not found: {file_path}")
    st.stop()


st.subheader(f"{dataset} Records")

st.caption(f"Total records: {len(df)}")

st.dataframe(
    df,
    hide_index=True,
    use_container_width=True
)

# Get columns and data types
columns = df.columns.tolist()

is_number = {
    column: pd.api.types.is_numeric_dtype(df[column])
    for column in columns
}

# Create tabs
add_tab, edit_tab, delete_tab = st.tabs(
    ["Add a row", "Edit a row", "Delete a row"]
)


# ---------------- ADD ROW ----------------

with add_tab:

    with st.form("add_form"):

        st.write("Enter the new record")

        values = {}

        for column in columns:

            if is_number[column]:
                values[column] = st.number_input(
                    column,
                    value=0.0,
                    key=f"add_{column}"
                )

            else:
                values[column] = st.text_input(
                    column,
                    key=f"add_{column}"
                )

        if st.form_submit_button("Add row"):

            new_row = pd.DataFrame([values])

            df = pd.concat(
                [df, new_row],
                ignore_index=True
            )

            df.to_csv(file_path, index=False)

            st.success("New row added successfully!")
            st.rerun()


# ---------------- EDIT ROW ----------------

with edit_tab:

    if len(df) > 0:

        row_number = st.number_input(
            "Enter row number to edit",
            min_value=1,
            max_value=len(df),
            step=1,
            key="edit_row"
        )

        column = st.selectbox(
            "Choose column to edit",
            columns,
            key="edit_column"
        )

        current_value = df.iloc[row_number - 1][column]

        st.write("Current value:", current_value)

        if is_number[column]:

            new_value = st.number_input(
                "Enter new value",
                value=float(current_value),
                key="new_number"
            )

        else:

            new_value = st.text_input(
                "Enter new value",
                value=str(current_value),
                key="new_text"
            )

        if st.button("Save changes"):

            df.loc[row_number - 1, column] = new_value

            df.to_csv(file_path, index=False)

            st.success("Record updated successfully!")
            st.rerun()

    else:
        st.info("There are no records to edit.")


# ---------------- DELETE ROW ----------------

with delete_tab:

    if len(df) > 0:

        delete_number = st.number_input(
            "Enter row number to delete",
            min_value=1,
            max_value=len(df),
            step=1,
            key="delete_row"
        )

        sure = st.checkbox(
            "Yes, I want to delete this row"
        )

        if st.button("Delete row", disabled=not sure):

            df = df.drop(
                index=delete_number - 1
            ).reset_index(drop=True)

            df.to_csv(file_path, index=False)

            st.success("Record deleted successfully!")
            st.rerun()

    else:
        st.info("There are no records to delete.")
