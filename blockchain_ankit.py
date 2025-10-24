import streamlit as st
import hashlib
import datetime

# Streamlit App Title
st.set_page_config(page_title="Blockchain Ledger - Ankit", layout="wide")
st.title("🧱 Blockchain Ledger - Ankit")

# Initialize session state
if "previous_hash" not in st.session_state:
    st.session_state.previous_hash = "0000"
if "block_number" not in st.session_state:
    st.session_state.block_number = 0
if "ledger" not in st.session_state:
    st.session_state.ledger = []

# --- Sidebar Inputs ---
st.sidebar.header("Add New Transaction")
sender = st.sidebar.text_input("Sender Name")
receiver = st.sidebar.text_input("Receiver Name")
amount = st.sidebar.text_input("Amount")

def generate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

if st.sidebar.button("Add Block"):
    if not sender or not receiver or not amount:
        st.sidebar.error("Please fill all fields!")
    else:
        st.session_state.block_number += 1
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data = f"Block:{st.session_state.block_number}|{sender}{receiver}{amount}{st.session_state.previous_hash}{timestamp}"
        block_hash = generate_hash(data)

        block_data = {
            "Block #": st.session_state.block_number,
            "Sender": sender,
            "Receiver": receiver,
            "Amount": amount,
            "Timestamp": timestamp,
            "Prev Hash": st.session_state.previous_hash,
            "Hash": block_hash
        }

        st.session_state.ledger.append(block_data)
        st.session_state.previous_hash = block_hash
        st.sidebar.success("✅ Block Added Successfully!")

# --- Display Blockchain Ledger ---
st.subheader("📜 Blockchain Ledger")
if len(st.session_state.ledger) == 0:
    st.info("No blocks yet. Add a transaction from the sidebar!")
else:
    for block in st.session_state.ledger:
        st.markdown(f"""
        **Block #{block['Block #']}**
        - Sender: `{block['Sender']}`
        - Receiver: `{block['Receiver']}`
        - Amount: `{block['Amount']}`
        - Timestamp: `{block['Timestamp']}`
        - Prev Hash: `{block['Prev Hash']}`
        - Hash: `{block['Hash']}`
        ---
        """)

