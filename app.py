import streamlit as st
import pandas as pd


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Real Estate Price Prediction System",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# LOAD CSS
# =========================================================

def load_css():
    try:
        with open("style.css", "r", encoding="utf-8") as file:
            css = file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )

    except FileNotFoundError:
        st.warning("style.css file not found.")


load_css()


# =========================================================
# DATA
# =========================================================

LOCATION_PRICE = {
    "Kolkata": 6000,
    "Howrah": 4500,
    "New Town": 7000,
    "Salt Lake": 8000,
    "Rajarhat": 5500,
    "Dum Dum": 5000
}


PROPERTY_TYPES = [
    "Apartment",
    "Villa",
    "Independent House"
]


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("🏠 Real Estate")

    st.caption("Price Prediction System")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "🔮 Price Predictor",
            "🏘️ Properties",
            "ℹ️ About"
        ]
    )

    st.divider()

    st.subheader("💡 Quick Tip")

    st.info(
        "Use accurate property details "
        "for a better estimated valuation."
    )

    st.divider()

    st.caption("Smart • Simple • Modern")
    st.caption("© 2026 Real Estate Predictor")


# =========================================================
# HOME
# =========================================================

if page == "🏠 Home":

    st.title("🏠 Real Estate Price Prediction System")

    st.subheader(
        "Find the Estimated Value of Your Property"
    )

    st.write(
        "Get a quick estimated market value using "
        "location, area, bedrooms, bathrooms and "
        "other important property features."
    )

    st.divider()

    # -----------------------------------------------------
    # INTRO CARDS
    # -----------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            """
            ### 🔮 Instant Prediction

            Enter your property details and
            get an estimated property value.
            """
        )

    with col2:

        st.success(
            """
            ### 📊 Clear Valuation

            View estimated price, price per sq.ft
            and property information.
            """
        )

    st.write("")

    # -----------------------------------------------------
    # FEATURES
    # -----------------------------------------------------

    st.header("Why Choose This System?")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("⚡", "Fast")
        st.caption("Instant estimate")

    with c2:
        st.metric("🎯", "Simple")
        st.caption("Easy to use")

    with c3:
        st.metric("📊", "Informative")
        st.caption("Clear breakdown")

    with c4:
        st.metric("💰", "Practical")
        st.caption("Understand value")

    st.write("")

    # -----------------------------------------------------
    # PLATFORM OVERVIEW
    # -----------------------------------------------------

    st.header("📈 Platform Overview")

    s1, s2, s3, s4 = st.columns(4)

    with s1:
        st.metric("📍 Locations", "6+")

    with s2:
        st.metric("🏠 Property Types", "3")

    with s3:
        st.metric("🔢 Input Factors", "8")

    with s4:
        st.metric("⚡ Result", "Instant")

    st.write("")

    # -----------------------------------------------------
    # CALL TO ACTION
    # -----------------------------------------------------

    st.success(
        "🚀 Ready to estimate your property? "
        "Select '🔮 Price Predictor' from the sidebar."
    )


# =========================================================
# PRICE PREDICTOR
# =========================================================

elif page == "🔮 Price Predictor":

    st.title("🔮 Property Price Predictor")

    st.write(
        "Enter your property details below "
        "to calculate an estimated value."
    )

    st.divider()

    st.header("🏡 Property Details")

    left, right = st.columns(2)

    # -----------------------------------------------------
    # LEFT
    # -----------------------------------------------------

    with left:

        location = st.selectbox(
            "📍 Location",
            list(LOCATION_PRICE.keys())
        )

        property_type = st.selectbox(
            "🏠 Property Type",
            PROPERTY_TYPES
        )

        area = st.number_input(
            "📐 Area (sq ft)",
            min_value=300,
            max_value=10000,
            value=1000,
            step=50
        )

        bedrooms = st.selectbox(
            "🛏️ Bedrooms",
            [1, 2, 3, 4, 5]
        )

    # -----------------------------------------------------
    # RIGHT
    # -----------------------------------------------------

    with right:

        bathrooms = st.selectbox(
            "🚿 Bathrooms",
            [1, 2, 3, 4, 5]
        )

        floor = st.number_input(
            "🏢 Floor",
            min_value=0,
            max_value=50,
            value=2,
            step=1
        )

        parking = st.selectbox(
            "🚗 Parking",
            ["Yes", "No"]
        )

        age = st.number_input(
            "🏗️ Property Age (years)",
            min_value=0,
            max_value=100,
            value=5,
            step=1
        )

    st.write("")

    # -----------------------------------------------------
    # PREDICT BUTTON
    # -----------------------------------------------------

    if st.button(
        "🔮 PREDICT PROPERTY PRICE",
        use_container_width=True
    ):

        # Base price
        price_per_sqft = LOCATION_PRICE[location]

        # Property type
        if property_type == "Villa":
            price_per_sqft += 150

        elif property_type == "Independent House":
            price_per_sqft += 10000
        # Bedrooms
        price_per_sqft += bedrooms * 200

        # Bathrooms
        price_per_sqft += bathrooms * 100

        # Parking
        if parking == "Yes":
            price_per_sqft += 300

        # Property age
        price_per_sqft -= age * 50

        # Minimum price
        price_per_sqft = max(
            price_per_sqft,
            1000
        )

        # Final price
        predicted_price = area * price_per_sqft

        minimum_price = predicted_price * 0.90
        maximum_price = predicted_price * 1.10

        st.divider()

        # -------------------------------------------------
        # MAIN RESULT
        # -------------------------------------------------

        st.success("🏠 PROPERTY PRICE ESTIMATION")

        st.metric(
            "Estimated Market Value",
            f"₹{predicted_price:,.0f}"
        )

        st.write("")

        # -------------------------------------------------
        # METRICS
        # -------------------------------------------------

        m1, m2, m3, m4 = st.columns(4)

        with m1:
            st.metric(
                "📐 Area",
                f"{area:,} sq ft"
            )

        with m2:
            st.metric(
                "💵 Price / Sq Ft",
                f"₹{price_per_sqft:,.0f}"
            )

        with m3:
            st.metric(
                "🛏️ Bedrooms",
                bedrooms
            )

        with m4:
            st.metric(
                "🚿 Bathrooms",
                bathrooms
            )

        st.write("")

        # -------------------------------------------------
        # PRICE RANGE
        # -------------------------------------------------

        st.header("📊 Estimated Price Range")

        r1, r2 = st.columns(2)

        with r1:

            st.warning(
                f"""
                ### 🔻 Minimum Estimate

                ## ₹{minimum_price:,.0f}

                90% of estimated value
                """
            )

        with r2:

            st.success(
                f"""
                ### 🔺 Maximum Estimate

                ## ₹{maximum_price:,.0f}

                110% of estimated value
                """
            )

        st.write("")

        # -------------------------------------------------
        # CHART
        # -----------------------------------------------------

        chart_col, summary_col = st.columns(
            [1.2, 1]
        )

        with chart_col:

            st.header("📈 Price Comparison")

            chart_data = pd.DataFrame(
                {
                    "Price": [
                        minimum_price,
                        predicted_price,
                        maximum_price
                    ]
                },
                index=[
                    "Minimum",
                    "Predicted",
                    "Maximum"
                ]
            )

            st.bar_chart(
                chart_data,
                use_container_width=True
            )

        # -------------------------------------------------
        # SUMMARY
        # -------------------------------------------------

        with summary_col:

            st.header("📝 Property Summary")

            summary = pd.DataFrame(
                [
                    ["📍 Location", str(location)],
                    ["🏠 Property Type", str(property_type)],
                    ["📐 Area", f"{area:,} sq ft"],
                    ["🛏️ Bedrooms", str(bedrooms)],
                    ["🚿 Bathrooms", str(bathrooms)],
                    ["🏢 Floor", str(floor)],
                    ["🚗 Parking", str(parking)],
                    ["🏗️ Property Age", f"{age} years"]
                ],
                columns=[
                    "Feature",
                    "Value"
                ]
            )

            # Prevent PyArrow error
            summary = summary.astype(str)

            st.dataframe(
                summary,
                use_container_width=True,
                hide_index=True
            )

        st.write("")

        st.warning(
            "⚠️ This version uses predefined rule-based pricing. "
            "It is an estimated value and not an official market quotation."
        )


# =========================================================
# PROPERTIES
# =========================================================

elif page == "🏘️ Properties":

    st.title("🏘️ Featured Properties")

    st.write(
        "Sample properties for project demonstration."
    )

    st.divider()

    p1, p2, p3 = st.columns(3)

    with p1:

        st.info(
            """
            ## 🏢 Modern City Apartment

            📍 New Town

            🏠 Apartment

            📐 1,450 sq ft

            ### ₹1.18 Cr
            """
        )

    with p2:

        st.success(
            """
            ## 🏡 Premium Salt Lake Home

            📍 Salt Lake

            🏠 Independent House

            📐 2,100 sq ft

            ### ₹2.05 Cr
            """
        )

    with p3:

        st.warning(
            """
            ## 🏘️ Rajarhat Family Villa

            📍 Rajarhat

            🏠 Villa

            📐 2,500 sq ft

            ### ₹1.95 Cr
            """
        )

    st.write("")

    st.header("📍 Supported Locations")

    location_data = pd.DataFrame(
        [
            [name, f"₹{price:,}", "Available"]
            for name, price in LOCATION_PRICE.items()
        ],
        columns=[
            "Location",
            "Base Price / Sq Ft",
            "Status"
        ]
    )

    st.dataframe(
        location_data,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# ABOUT
# =========================================================

elif page == "ℹ️ About":

    st.title("ℹ️ About the Project")

    st.subheader(
        "🏠 Real Estate Price Prediction System"
    )

    st.write(
        "A Python and Streamlit based property "
        "valuation project designed to estimate "
        "real estate prices using property details."
    )

    st.divider()

    # -----------------------------------------------------
    # HOW IT WORKS
    # -----------------------------------------------------

    st.header("🧠 How It Works")

    st.write(
        "The system uses location, property type, area, "
        "bedrooms, bathrooms, floor, parking and property "
        "age to calculate an estimated property value."
    )

    st.write(
        "The current system uses predefined pricing rules "
        "instead of a trained Machine Learning model."
    )

    st.divider()

    # -----------------------------------------------------
    # TECHNOLOGIES
    # -----------------------------------------------------

    st.header("🛠️ Technologies Used")

    t1, t2, t3, t4 = st.columns(4)

    with t1:
        st.info(
            """
            ### 🐍 Python

            Application logic
            """
        )

    with t2:
        st.success(
            """
            ### 🎈 Streamlit

            Web interface
            """
        )

    with t3:
        st.warning(
            """
            ### 🐼 Pandas

            Data handling
            """
        )

    with t4:
        st.info(
            """
            ### 🎨 CSS

            Visual design
            """
        )

    st.write("")

    # -----------------------------------------------------
    # FACTORS
    # -----------------------------------------------------

    st.header("🔢 Prediction Factors")

    factors = [
        (
            "01",
            "Location",
            "Base price depends on selected area."
        ),
        (
            "02",
            "Property Type",
            "Different property types receive adjustments."
        ),
        (
            "03",
            "Area",
            "Larger area increases total valuation."
        ),
        (
            "04",
            "Bedrooms",
            "Bedroom count affects price."
        ),
        (
            "05",
            "Bathrooms",
            "Bathroom count affects price."
        ),
        (
            "06",
            "Parking",
            "Parking adds a small premium."
        ),
        (
            "07",
            "Property Age",
            "Older properties receive an age adjustment."
        ),
        (
            "08",
            "Price Range",
            "Final result includes a ±10% estimated range."
        )
    ]

    for number, title, description in factors:

        with st.container(border=True):

            c1, c2 = st.columns([0.12, 0.88])

            with c1:
                st.subheader(number)

            with c2:

                st.markdown(
                    f"**{title}**"
                )

                st.caption(
                    description
                )

    st.write("")

    st.info(
        "📌 Project Note: A trained Machine Learning model "
        "can be added later to make the prediction more "
        "data-driven."
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "🏠 Real Estate Price Prediction System • "
    "Smart • Simple • Modern • © 2026"
)
