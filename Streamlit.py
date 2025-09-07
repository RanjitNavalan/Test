import streamlit as st
import random

st.title("🎭 Excuse Generator ")

EXCUSES = {
    "Work": [
        "Veetla Current Cut.",
        "Nan nalaiku planned sick leave.",
        "Paati saethutanga.",
    ],
    "School": [
        "Thata saethutanga.",
        "Antha oru question matum dhan padikala.",
        "Stomach pain sir.",
    ],
    "Gym": [
        "Master kaal vali.",
        "Master kai vali.",
        "Master muthugu vali.",
    ],
}

EMOJIS = ["😂", "😅", "🙈", "🙄", "🤔", "🤧", "🤕"]

category = st.selectbox("Choose a category", list(EXCUSES.keys()))

if st.button("Generate Excuse"):
    excuse = random.choice(EXCUSES[category])
    emoji = random.choice(EMOJIS)
    st.success(f"{excuse} {emoji}")
else:
    st.info("Pick a category and click the button to get an excuse!")