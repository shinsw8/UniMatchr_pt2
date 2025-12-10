# UniMatchr: Find Your Next Higher Ed Match ;)
## By: Stephanie Shin and Lika Davtian

# Part 2 - Preferences Page

# importing necessary libraries
import pandas as pd
import numpy as np
import matplotlib as plt
import streamlit as st

st.set_page_config(page_title="College Finder Preferences", layout="centered")


# Initialize session state
if "page" not in st.session_state:
   st.session_state.page = 0  # 0 = intro page
if "answers" not in st.session_state:
   st.session_state.answers = {}


# Questions data
questions = [
   {"type": "text", "label": "🏡 Where's home for you?", "key": "home_input"},
   {"type": "radio", "label": "🌍 Close to home or far away?",
    "options": ["Close 🏠", "Somewhere 🚗", "Anywhere! ✈️"], "key": "proximity_radio"},
   {"type": "multiselect", "label": "🇺🇸 Pick your dream US states!",
    "options": [
        "AL","AK","AZ","AR","CA","CO","CT","DE","FL","GA","HI","ID","IL","IN",
        "IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV",
        "NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN",
        "TX","UT","VT","VA","WA","WV","WI","WY"], "key": "states_select"},
   {"type": "text", "label": "🎓 What major excites you?", "key": "major_input"},
   {"type": "radio", "label": "📝 How picky are you?",
    "options": ["Only the most selective 💎", "Somewhere in the middle 🤔", "I’m open! 🌈"], "key": "acceptance_radio"},
   {"type": "radio", "label": "💰 What’s your budget for a year of college?",
    "options": ["<$10k 💸", "$10k–$20k 💵", "$20k–$40k 💳", "$40k+ 🏦"], "key": "tuition_radio"},
]


# Show a question
def show_question(index):
   q = questions[index]
   st.markdown(f"### {q['label']}")
   if q["type"] == "text":
       st.session_state.answers[q["key"]] = st.text_input("", key=q["key"])
   elif q["type"] == "radio":
       st.session_state.answers[q["key"]] = st.radio("", q["options"], key=q["key"], horizontal=True)
   elif q["type"] == "multiselect":
       st.session_state.answers[q["key"]] = st.multiselect("", q["options"], key=q["key"])

