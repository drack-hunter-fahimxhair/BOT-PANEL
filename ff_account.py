# -*- coding: utf-8 -*-
"""MAHIR TCP: bot account UID/PASS আনে নিজের API থেকে (main.py এর সাথে compatible)।"""
import os, json, re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_URL = os.getenv("MAHIR_API_URL", "https://mahirtcpwebaccunt.vercel.app/api")
API_PASS = os.getenv("MAHIR_API_PASS", "wollcome my user")
TIMEOUT = 90

# main.py এই মানগুলো bot এর .py ফাইলে বসায়, তাই quote/backslash/newline বাদ
def _valid_uid(v):
    return re.fullmatch(r"\d{5,20}", v) is not None


def _valid_pass(v):
    return v != API_PASS and re.fullmatch(r"[^'\"\\\r\n]{4,128}", v) is not None


def create_account_sync(name_prefix, custom_bio=None, guild_id="", region="BD"):
    name = (name_prefix or "MAHIR").strip()
    url = f"{API_URL}?{urlencode({'name': name, 'pass': API_PASS})}"
    try:
        req = Request(url, headers={"User-Agent": "MahirPanel/1.0", "Accept": "application/json"})
        with urlopen(req, timeout=TIMEOUT) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"[-] API error: {e}")
        return None

    if not isinstance(data, dict) or data.get("status") != "success":
        print("[-] API থেকে success আসেনি")
        return None

    uid = str(data.get("UID") or "")
    password = str(data.get("PASS") or "")
    if not _valid_uid(uid) or not _valid_pass(password):
        print("[-] API response এ সঠিক UID/PASS নেই")
        return None

    return {"bot_uid": uid, "password": password,
            "nickname": data.get("NAME") or name,
            "account_id": data.get("ACC_ID"),
            "region": (region or "BD").upper()}


if __name__ == "__main__":
    print(create_account_sync(input("Bot Name Prefix: ")))
