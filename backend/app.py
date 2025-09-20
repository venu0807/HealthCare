import streamlit as st
import requests

API_BASE = "http://127.0.0.1:8000/api"

# Initialize token in session state
if "token" not in st.session_state:
    st.session_state.token = None

def login(email, password):
    resp = requests.post(
        f"{API_BASE}/auth/login/",
        json={"email": email, "password": password}
    )
    if resp.status_code == 200:
        return resp.json()["access"]
    else:
        st.error("Login failed: " + resp.json().get("error", "Unknown error"))
        return None

def fetch_patients(token):
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(f"{API_BASE}/patients/", headers=headers)
    if resp.status_code == 200:
        return resp.json()
    else:
        st.error("Failed to fetch patients")
        return []

def fetch_doctors(token):
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(f"{API_BASE}/doctors/", headers=headers)
    if resp.status_code == 200:
        return resp.json()
    else:
        st.error("Failed to fetch doctors")
        return []

def fetch_mappings(token):
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(f"{API_BASE}/mappings/", headers=headers)
    if resp.status_code == 200:
        return resp.json()
    else:
        st.error("Failed to fetch mappings")
        return []


st.title("Healthcare Application")

if st.session_state.token is None:
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")
        if submitted:
            token = login(email, password)
            if token:
                st.session_state.token = token
                st.success("Logged in successfully")
                st.stop()
else:
    st.success("You are logged in.")

    # Display patients
    patients = fetch_patients(st.session_state.token)
    st.subheader("Patients")
    if patients:
        st.dataframe(patients)
    else:
        st.info("No patient data found.")

    # Display doctors
    doctors = fetch_doctors(st.session_state.token)
    st.subheader("Doctors")
    if doctors:
        st.dataframe(doctors)
    else:
        st.info("No doctor data found.")

    # display mapping
    # mappings = fetch_mappings(st.session_state.token)
    # st.subheader("Patient-Doctor Mappings")
    # if mappings:
    #     st.dataframe(mappings)  # Shows patient_name, doctor_name and other info
    # else:
    #     st.info("No patient-doctor mappings found.")




    patient_options = {p["id"]: p["name"] for p in patients}
    selected_patient_id = st.selectbox("Select Patient", options=list(patient_options.keys()),
                                       format_func=lambda x: patient_options[x])

    if selected_patient_id:
        resp = requests.get(f"{API_BASE}/mappings/patient/{selected_patient_id}/",
                            headers={"Authorization": f"Bearer {st.session_state.token}"})
        if resp.status_code == 200:
            assigned_doctors = resp.json()
            st.write(f"Doctors assigned to {patient_options[selected_patient_id]}:")
            st.table(assigned_doctors)
        else:
            st.error("Failed to fetch assigned doctors")

    if st.button("Logout"):
        st.session_state.token = None
        st.stop()
