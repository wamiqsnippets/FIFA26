import streamlit as st

st.set_page_config(
    page_title="FIFA FootyCast 26",
    page_icon="⚽",
    layout="wide"
)

# ==========================
# HEADER
# ==========================

left_space, center_content, right_button = st.columns([1, 4, 1])

with center_content:

    logo_col, title_col = st.columns([1, 5])

    with logo_col:
        st.image("src/WC.png", width=90)

    with title_col:
        st.markdown(
            "<h1 style='padding-top:20px;'>FIFA FOOTYCAST 26</h1>",
            unsafe_allow_html=True
        )

with right_button:
    st.button("World Cup Winning Analytics")
# ==========================
# MAIN SECTION
# ==========================

left, right = st.columns([2, 1])

# MVP Section
with left:
    st.subheader("MVP")

    st.container(border=True)

    st.image(
        "src/ronaldo-removebg-preview.png",
        width=400
    )

    st.markdown("## Cristiano Ronaldo")

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric("Goals", "32")
    metric2.metric("Assists", "11")
    metric3.metric("xG", "27.5")
    metric4.metric("Minutes", "2800")

# Right Side
with right:

    st.subheader("Top Teams")

    st.container(border=True)

    st.write("1. Spain")
    st.write("2. Argentina")
    st.write("3. France")
    st.write("4. Brazil")
    st.write("5. England")
    st.write("6. Germany")
    st.write("7. Portugal")

    st.markdown("---")

    st.subheader("Top Players")

    st.container(border=True)

    st.write("1. Mbappé")
    st.write("2. Haaland")
    st.write("3. Bellingham")
    st.write("4. Vinicius Jr")
    st.write("5. Kane")
    st.write("6. Lautaro")
    st.write("7. Ronaldo")