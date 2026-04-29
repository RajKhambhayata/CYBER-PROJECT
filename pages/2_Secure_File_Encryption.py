from __future__ import annotations
import streamlit as st
from cryptography.fernet import Fernet, InvalidToken

st.set_page_config(page_title="Secure File Center", page_icon="🔐", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600&display=swap');
:root {
    --bg: #05080f;
    --panel: rgba(13, 20, 35, 0.7);
    --panel-border: rgba(255, 255, 255, 0.08);
    --primary: #00f2ff;
    --text: #e2e8f0;
    --glass: blur(12px);
    --radius: 24px;
}
html, body, [data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at 50% -20%, #1a2a4a 0%, #05080f 80%) !important;
    color: var(--text);
}
.block-container {padding-top: 2rem !important; max-width: 1440px;}
.card {
    background: var(--panel);
    border: 1px solid var(--panel-border);
    border-radius: var(--radius);
    backdrop-filter: var(--glass);
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}
h1,h2,h3 {font-family:'Plus Jakarta Sans', sans-serif !important; color: #fff;}
p, span, label, div {font-family: 'Inter', sans-serif;}
</style>
""", unsafe_allow_html=True)

st.title("Secure File Center")
st.caption("Encrypt a file with Fernet and download both the encrypted file and its key. To decrypt, upload the same encrypted file and matching key, then click decrypt.")

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Encrypt a file")

    upload_file = st.file_uploader("Choose file to encrypt", key="encrypt_file")

    if "encrypted_output" not in st.session_state:
        st.session_state.encrypted_output = None
    if "encryption_key" not in st.session_state:
        st.session_state.encryption_key = None
    if "encrypted_name" not in st.session_state:
        st.session_state.encrypted_name = None
    if "key_name" not in st.session_state:
        st.session_state.key_name = None

    if st.button("Encrypt File", use_container_width=True):
        if upload_file is None:
            st.warning("Please upload a file first.")
        else:
            try:
                file_bytes = upload_file.getvalue()
                key = Fernet.generate_key()
                cipher = Fernet(key)
                encrypted_data = cipher.encrypt(file_bytes)

                st.session_state.encrypted_output = encrypted_data
                st.session_state.encryption_key = key
                st.session_state.encrypted_name = f"{upload_file.name}.encrypted"
                st.session_state.key_name = f"{upload_file.name}.key"

                st.success("File encrypted successfully.")
            except Exception as e:
                st.error(f"Encryption failed: {e}")

    if st.session_state.encrypted_output is not None and st.session_state.encryption_key is not None:
        d1, d2 = st.columns(2)
        with d1:
            st.download_button(
                "Download Encrypted File",
                data=st.session_state.encrypted_output,
                file_name=st.session_state.encrypted_name,
                mime="application/octet-stream",
                use_container_width=True,
            )
        with d2:
            st.download_button(
                "Download Fernet Key",
                data=st.session_state.encryption_key,
                file_name=st.session_state.key_name,
                mime="application/octet-stream",
                use_container_width=True,
            )

    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Decrypt a file")

    encrypted_file = st.file_uploader("Upload encrypted file", key="decrypt_file")
    key_file = st.file_uploader("Upload Fernet key", key="decrypt_key")

    if "decrypted_output" not in st.session_state:
        st.session_state.decrypted_output = None
    if "decrypted_name" not in st.session_state:
        st.session_state.decrypted_name = None

    if st.button("Decrypt File", use_container_width=True):
        if encrypted_file is None or key_file is None:
            st.warning("Please upload both the encrypted file and the key file.")
        else:
            try:
                encrypted_bytes = encrypted_file.getvalue()
                key_bytes = key_file.getvalue().strip()

                cipher = Fernet(key_bytes)
                decrypted_data = cipher.decrypt(encrypted_bytes)

                original_name = encrypted_file.name
                if original_name.endswith(".encrypted"):
                    original_name = original_name[:-10]
                else:
                    original_name = f"restored_{original_name}"

                st.session_state.decrypted_output = decrypted_data
                st.session_state.decrypted_name = original_name

                st.success("File decrypted successfully.")
            except InvalidToken:
                st.error("Decryption failed. Please make sure you uploaded the correct encrypted file and matching Fernet key.")
            except Exception as e:
                st.error(f"Decryption failed: {e}")

    if st.session_state.decrypted_output is not None:
        st.download_button(
            "Download Decrypted File",
            data=st.session_state.decrypted_output,
            file_name=st.session_state.decrypted_name,
            mime="application/octet-stream",
            use_container_width=True,
        )

    st.markdown('</div>', unsafe_allow_html=True)
    