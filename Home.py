import streamlit as st

st.set_page_config(page_title="Agri Suite", page_icon="🧑‍🌾", layout="wide", initial_sidebar_state="expanded")

st.title("🧑‍🌾 Agri Suite / കാർഷിക സ്യൂട്ട്")
st.markdown("*Unified dashboards: Disease Detection, Farm Planning, Weather Advisory, and Agri Market*")
st.markdown("*ഏകീകൃത ഡാഷ്ബോർഡുകൾ: രോഗ കണ്ടെത്തൽ, കൃഷി ആസൂത്രണം, കാലാവസ്ഥാ ഉപദേശം, കാർഷിക വിപണി*")

st.markdown("---")

st.header("📚 Available Dashboards / ലഭ്യമായ ഡാഷ്ബോർഡുകൾ")
st.markdown(
    """
    - **🌿 Crop Leaf Disease Detector / ഇല രോഗ കണ്ടെത്തൽ**: Classify diseases from leaf images using a ViT model.
    - **🌾 KeralaFarmAssist / കേരള കൃഷി സഹായി**: Plan cultivation costs, compare approaches, and export reports.
    - **☀️ Krishi Sakhi (Weather Advisory) / കൃഷി സഖി**: Stage-aware advisories with Malayalam support based on local forecast.
    - **🏪 Agri Market / കാർഷിക വിപണി**: Agriculture market analysis and trading platform.
    """
)

st.info("Use the sidebar to navigate to any dashboard page. / ഏതെങ്കിലും ഡാഷ്ബോർഡ് പേജിലേക്ക് പോകാൻ സൈഡ്ബാറ് ഉപയോഗിക്കുക.")



