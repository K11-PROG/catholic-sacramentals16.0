import os
import json
import streamlit as st

# Always use absolute path relative to current script
DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "sacramentals.json")

def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    st.set_page_config(page_title="Catholic Sacramentals", layout="centered")
    st.title("Catholic Sacramentals")
    data = load_data()

    for item in data:
        st.subheader(item["name"])
        st.write(item["description"])

if __name__ == "__main__":
    main()
