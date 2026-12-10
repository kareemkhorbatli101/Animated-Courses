# -*- coding: utf-8 -*-
"""Shared speaker records for the Unit 6 case pack conversations."""

DEPOT = "the depot, outside Damascus"
DEPOT_AR = "المستودع، خارج دمشق"
HO = "head office, Damascus"
HO_AR = "المكتب الرئيسي، دمشق"

RAMI_DAM = {
    "name": "Rami", "role": "Import Manager, Bashak",
    "roleAr": "مدير الاستيراد، باشاك",
    "place": "the import desk, Damascus", "placeAr": "مكتب الاستيراد، دمشق",
    "backdrop": "damascus", "look": "rami", "color": "#6c8cff",
    "voice": "en-US-EricNeural", "rate": "-5%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

DELGADO = {
    "name": "Mr. Delgado", "role": "Westgate Metals",
    "roleAr": "ويستغيت ميتالز",
    "place": "Westgate Metals, abroad", "placeAr": "ويستغيت ميتالز، الخارج",
    "backdrop": "plant", "look": "delgado", "color": "#f5b942",
    "voice": "en-GB-ThomasNeural", "rate": "-5%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

DANA_DEPOT = {
    "name": "Ms. Dana", "role": "depot supervisor",
    "roleAr": "مشرفة المستودع",
    "place": DEPOT, "placeAr": DEPOT_AR,
    "backdrop": "plant", "look": "huda", "color": "#f28fb1",
    "voice": "en-US-JennyNeural", "rate": "-4%",
    "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"}

HANI_DEPOT = {
    "name": "Hani", "role": "gate clerk", "roleAr": "كاتب البوّابة",
    "place": DEPOT, "placeAr": DEPOT_AR,
    "backdrop": "plant", "look": "omar", "color": "#4fd1a5",
    "voice": "en-US-BrianNeural", "rate": "-4%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

FADI_DEPOT = {
    "name": "Fadi", "role": "Admin", "roleAr": "الإدارة",
    "place": DEPOT, "placeAr": DEPOT_AR,
    "backdrop": "plant", "look": "fadi", "color": "#8f7bff",
    "voice": "en-GB-RyanNeural", "rate": "-4%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

KARIM_DEPOT = {
    "name": "Karim", "role": "Finance & Accounts",
    "roleAr": "المالية والحسابات",
    "place": DEPOT, "placeAr": DEPOT_AR,
    "backdrop": "plant", "look": "mansour", "color": "#6c8cff",
    "voice": "en-US-GuyNeural", "rate": "-5%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

KARIM_BOARD = dict(KARIM_DEPOT, place=HO, placeAr=HO_AR, backdrop="boardroom")

TAREK_BOARD = {
    "name": "Mr. Tarek", "role": "General Manager", "roleAr": "المدير العام",
    "place": HO, "placeAr": HO_AR,
    "backdrop": "boardroom", "look": "tarek", "color": "#f5b942",
    "voice": "en-US-GuyNeural", "rate": "-6%",
    "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"}

LINA_HO = {
    "name": "Lina", "role": "Financial Manager", "roleAr": "المديرة المالية",
    "place": HO, "placeAr": HO_AR,
    "backdrop": "damascus", "look": "lina", "color": "#f28fb1",
    "voice": "en-GB-SoniaNeural", "rate": "-5%",
    "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"}


def pair(left, right):
    """Return a speakers dict from two records, adding the sides."""
    (lk, lv), (rk, rv) = left, right
    return {lk: dict(lv, side="left"), rk: dict(rv, side="right")}
