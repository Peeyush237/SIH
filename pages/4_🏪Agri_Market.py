import streamlit as st
import os
import runpy

st.title("🏪 Agri Market — Project / കാർഷിക വിപണി — പ്രോജക്റ്റ്")
st.info("This page loads and runs the Streamlit app entry point. / ഈ പേജ് സ്ട്രീംലിറ്റ് ആപ്പ് എൻട്രി പോയിന്റ് ലോഡ് ചെയ്യുകയും പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുന്നു.")

PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))

# Try common entry script names under SIH2 folder
CANDIDATE_FILES = [
    os.path.join(PROJECT_ROOT, "SIH2", "app.py"),
    os.path.join(PROJECT_ROOT, "SIH2", "main.py"),
    os.path.join(PROJECT_ROOT, "SIH2", "streamlit_app.py"),
    os.path.join(PROJECT_ROOT, "SIH2", "SIH2", "app.py"),
    os.path.join(PROJECT_ROOT, "SIH2", "SIH2", "main.py"),
]

entry = next((p for p in CANDIDATE_FILES if os.path.exists(p)), None)

if not entry:
    st.error("Could not find a Streamlit entry script in the SIH2 folder (looked for app.py/main.py/streamlit_app.py). Please tell me which file to run. / SIH2 ഫോൾഡറിൽ സ്ട്രീംലിറ്റ് എൻട്രി സ്ക്രിപ്റ്റ് കണ്ടെത്താൻ കഴിഞ്ഞില്ല. ഏത് ഫയൽ പ്രവർത്തിപ്പിക്കണമെന്ന് പറയുക.")
else:
    st.success(f"Loading app from: {entry} / ആപ്പ് ലോഡ് ചെയ്യുന്നു: {entry}")
    # Change working directory so relative paths inside SIH2 work
    cwd = os.getcwd()
    try:
        os.chdir(os.path.dirname(entry))
        # Execute the found script in this process
        runpy.run_path(entry, run_name="__main__")
    finally:
        os.chdir(cwd)



