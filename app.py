import streamlit as st

st.set_page_config(
    page_title="Protective Workwear Fabric Advisor",
    page_icon="🦺",
    layout="wide"
)

# ---------- Styling ----------
st.markdown("""
<style>
    .main {background-color: #f6f8fb;}
    .hero {
        padding: 1.6rem;
        border-radius: 16px;
        background: linear-gradient(120deg, #12304a, #236477);
        color: white;
        margin-bottom: 1rem;
    }
    .hero h1 {color: white; margin-bottom: .35rem;}
    .result-card {
        padding: 1rem 1.2rem;
        border-radius: 12px;
        background: white;
        border: 1px solid #e4eaf0;
        margin: .55rem 0;
    }
    .small-note {color: #526273; font-size: .9rem;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🦺 Protective Workwear Fabric Advisor</h1>
    <p>Choose a workplace hazard and explore textile features that may help
    improve workwear protection, comfort, and visibility.</p>
</div>
""", unsafe_allow_html=True)

st.write("### Project Information")
col1, col2 = st.columns(2)
with col1:
    st.info("**Roll No.:** 25TE095")
with col2:
    st.info("**Department:** Textile Engineering")

st.divider()

# Recommendations are educational examples, not certification or PPE selection.
recommendations = {
    "Heat": {
        "summary": "Workplaces with high temperatures or exposure to hot environments.",
        "features": [
            ("Heat-resistant material", "Choose materials designed for the relevant heat exposure."),
            ("Flame-resistant properties", "Consider flame-resistant fabrics where flash-fire or flame risks exist."),
            ("Thermal protection", "Use suitable insulation or layered construction when required."),
            ("Breathability", "Allow moisture vapour and heat to escape where the risk assessment permits.")
        ],
        "examples": "Examples include appropriately specified flame-resistant workwear fabrics and purpose-designed thermal protective textiles.",
        "care": "Check the garment's intended temperature range, care label, and applicable protective-workwear standards."
    },
    "Chemical Splash": {
        "summary": "Work involving possible splashes from chemicals or process liquids.",
        "features": [
            ("Chemical-resistant barrier", "Select a material tested for the exact chemical and concentration."),
            ("Liquid-repellent finish", "A suitable finish may help resist wetting, but it does not guarantee chemical protection."),
            ("Sealed seams", "Seam construction should reduce liquid entry where required."),
            ("Appropriate coverage", "Garment design should cover the areas identified by the workplace risk assessment.")
        ],
        "examples": "Examples include tested chemical-protective fabrics and compatible coated or laminated textile constructions.",
        "care": "There is no universally chemical-proof fabric. Verify compatibility with the exact chemical, concentration, exposure time, and garment design."
    },
    "Rain": {
        "summary": "Outdoor work in rain or wet conditions.",
        "features": [
            ("Waterproof or water-resistant layer", "Choose the level of water protection needed for the expected exposure."),
            ("Breathability", "A breathable construction can help reduce moisture build-up inside the garment."),
            ("Seam sealing", "Sealed seams can reduce water entry through stitching."),
            ("Durable construction", "Select fabric and closures suitable for repeated use and the work environment.")
        ],
        "examples": "Examples include coated or membrane-based waterproof-breathable fabrics.",
        "care": "Check waterproof performance, seam construction, garment condition, and care instructions."
    },
    "Low Visibility": {
        "summary": "Work near vehicles, moving equipment, or in dim-light conditions.",
        "features": [
            ("High-visibility background material", "Use conspicuous fluorescent material appropriate to the lighting conditions."),
            ("Retroreflective tape", "Reflective elements help return light towards its source in darkness."),
            ("Suitable placement", "Reflective bands should be positioned according to the relevant garment standard."),
            ("Comfort and durability", "The garment should remain comfortable and maintain its visibility features during use.")
        ],
        "examples": "Examples include high-visibility vests, jackets, and workwear with fluorescent and retroreflective components.",
        "care": "Check the required high-visibility class and applicable standard for the job. Replace garments when visibility components are damaged or faded."
    }
}

hazard = st.selectbox(
    "Select the workplace hazard",
    list(recommendations.keys()),
    help="Choose the main hazard you want the fabric advisor to consider."
)

workplace = st.selectbox(
    "Select the workplace",
    ["Factory / Manufacturing", "Construction Site", "Road Work", "Outdoor Work", "Chemical Processing", "Other"]
)

exposure = st.selectbox(
    "Expected exposure level",
    ["Occasional", "Regular", "Frequent / High"]
)

if st.button("Get Fabric Recommendations", type="primary", use_container_width=True):
    data = recommendations[hazard]
    st.divider()
    st.header(f"Recommended Textile Features for {hazard}")
    st.write(data["summary"])

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Workplace**")
        st.write(workplace)
    with c2:
        st.markdown("**Exposure level**")
        st.write(exposure)

    st.subheader("Suggested fabric features")
    for title, description in data["features"]:
        st.markdown(
            f'<div class="result-card"><strong>✓ {title}</strong><br>{description}</div>',
            unsafe_allow_html=True
        )

    st.subheader("Possible textile examples")
    st.write(data["examples"])

    st.warning(f"**Important check:** {data['care']}")

    st.success("Recommendation generated successfully.")

st.divider()
st.markdown("### About This Project")
st.write(
    "This educational application helps Textile Engineering students understand "
    "how protective workwear fabric features can be matched to common workplace hazards."
)
st.caption(
    "Disclaimer: This tool provides general educational guidance only. It does not "
    "certify fabrics, replace a workplace risk assessment, or select complete PPE. "
    "Always follow applicable safety standards and consult a qualified safety professional."
)
