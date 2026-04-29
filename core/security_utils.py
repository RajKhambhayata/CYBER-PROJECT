from __future__ import annotations
from urllib.parse import urlparse
from io import BytesIO
import os
import requests
import validators
from bs4 import BeautifulSoup
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

SAFE_TIMEOUT = 8


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    if not validators.url(url):
        raise ValueError("Please enter a valid website URL.")
    return url


def inspect_website(url: str) -> dict:
    target = normalize_url(url)
    response = requests.get(target, timeout=SAFE_TIMEOUT, headers={"User-Agent": "Professional SOC Dashboard Scanner/1.0"})
    headers = response.headers
    findings = []
    checks = {
        "Content-Security-Policy": ("High", "Missing Content-Security-Policy header"),
        "X-Frame-Options": ("Medium", "Missing X-Frame-Options header"),
        "X-Content-Type-Options": ("Medium", "Missing X-Content-Type-Options header"),
        "Strict-Transport-Security": ("Medium", "Missing Strict-Transport-Security header"),
        "Referrer-Policy": ("Low", "Missing Referrer-Policy header"),
    }
    for header, meta in checks.items():
        if header not in headers:
            findings.append({"Severity": meta[0], "Finding": meta[1]})
    if response.url.startswith("http://"):
        findings.append({"Severity": "Critical", "Finding": "Website is not forcing HTTPS"})
    soup = BeautifulSoup(response.text[:250000], "lxml")
    forms = soup.find_all("form")
    if any(str(f.get("action", "")).startswith("http://") for f in forms):
        findings.append({"Severity": "High", "Finding": "A form appears to send data over HTTP"})
    weak_cookies = sum(1 for cookie in response.cookies if not cookie.secure)
    if weak_cookies:
        findings.append({"Severity": "Medium", "Finding": f"{weak_cookies} cookie(s) were seen without the Secure flag"})
    penalty = sum({"Low": 5, "Medium": 10, "High": 18, "Critical": 28}[f["Severity"]] for f in findings)
    return {
        "Checked URL": response.url,
        "Website": urlparse(response.url).netloc,
        "Status Code": response.status_code,
        "Server": headers.get("Server", "Hidden / Not Shared"),
        "Safety Score": max(10, 100 - penalty),
        "Findings": findings,
        "Headers Seen": sorted(list(headers.keys()))[:20],
    }


def encrypt_uploaded_file(data: bytes, original_name: str):
    key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    cipher = AESGCM(key)
    encrypted = cipher.encrypt(nonce, data, None)
    payload = nonce + encrypted
    encrypted_name = f"{original_name}.enc"
    key_name = f"{original_name}.key"
    return payload, key, encrypted_name, key_name


def decrypt_uploaded_file(encrypted_data: bytes, key_data: bytes, original_name: str):
    key = key_data.strip().replace(b"\r", b"").replace(b"\n", b"")
    if len(key) not in (16, 24, 32):
        raise ValueError("Invalid key file. Please use the key downloaded from the encrypt section.")
    if len(encrypted_data) < 13:
        raise ValueError("Encrypted file is invalid or incomplete.")
    nonce = encrypted_data[:12]
    ciphertext = encrypted_data[12:]
    try:
        cipher = AESGCM(key)
        decrypted = cipher.decrypt(nonce, ciphertext, None)
    except Exception:
        raise ValueError("Decryption failed. Please make sure the encrypted file and key belong together.")
    if original_name.endswith('.enc'):
        restored_name = original_name[:-4]
    else:
        restored_name = f"restored_{original_name}"
    return decrypted, restored_name
