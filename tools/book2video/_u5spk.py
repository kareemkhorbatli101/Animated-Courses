# -*- coding: utf-8 -*-
"""Shared speaker records for the Unit 5 case pack conversations."""

RAMI_DAM = {
    "name": "Rami", "role": "Import Manager, Bashak",
    "roleAr": "مدير الاستيراد، باشاك",
    "place": "the import desk, Damascus", "placeAr": "مكتب الاستيراد، دمشق",
    "backdrop": "damascus", "look": "rami", "color": "#6c8cff",
    "voice": "en-US-EricNeural", "rate": "-5%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

RAMI_HO = dict(RAMI_DAM, place="head office, Damascus",
               placeAr="المكتب الرئيسي، دمشق")

DELGADO = {
    "name": "Mr. Delgado", "role": "Westgate Metals", "roleAr": "ويستغيت ميتالز",
    "place": "Westgate Metals, abroad", "placeAr": "ويستغيت ميتالز، الخارج",
    "backdrop": "port", "look": "delgado", "color": "#f5b942",
    "voice": "en-GB-ThomasNeural", "rate": "-5%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

SAMIR_PORT = {
    "name": "Mr. Samir", "role": "Komosh freight", "roleAr": "شحن كوموش",
    "place": "the port, Lattakia", "placeAr": "الميناء، اللاذقية",
    "backdrop": "port", "look": "kamau", "color": "#4fd1a5",
    "voice": "en-GB-ThomasNeural", "rate": "-6%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

DANA_DEPOT = {
    "name": "Ms. Dana", "role": "depot supervisor", "roleAr": "مشرفة المستودع",
    "place": "the depot, Damascus", "placeAr": "المستودع، دمشق",
    "backdrop": "damascus", "look": "huda", "color": "#f28fb1",
    "voice": "en-US-JennyNeural", "rate": "-4%",
    "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"}

DANA_HO = dict(DANA_DEPOT, place="head office, Damascus",
               placeAr="المكتب الرئيسي، دمشق")

MAYA_HO = {
    "name": "Ms. Maya", "role": "Alten IL", "roleAr": "ألتن آي إل",
    "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
    "backdrop": "damascus", "look": "maya", "color": "#f28fb1",
    "voice": "en-US-AriaNeural", "rate": "-4%",
    "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"}

KARIM_HO = {
    "name": "Karim", "role": "Finance & Accounts", "roleAr": "المالية والحسابات",
    "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
    "backdrop": "damascus", "look": "mansour", "color": "#6c8cff",
    "voice": "en-US-GuyNeural", "rate": "-5%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

CHEN = {
    "name": "Ms. Chen", "role": "NorthBridge, Shanghai",
    "roleAr": "نورث بريدج، شنغهاي",
    "place": "NorthBridge, Shanghai", "placeAr": "نورث بريدج، شنغهاي",
    "backdrop": "shanghai", "look": "chen", "color": "#f5b942",
    "voice": "en-US-MichelleNeural", "rate": "-5%",
    "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"}

TAREK_HO = {
    "name": "Mr. Tarek", "role": "General Manager", "roleAr": "المدير العام",
    "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
    "backdrop": "damascus", "look": "tarek", "color": "#f5b942",
    "voice": "en-US-GuyNeural", "rate": "-6%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}


def pair(left, right):
    """Return a speakers dict from two records, adding the sides."""
    (lk, lv), (rk, rv) = left, right
    return {lk: dict(lv, side="left"), rk: dict(rv, side="right")}
