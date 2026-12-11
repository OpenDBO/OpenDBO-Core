# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlStringUtil.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlStringUtil.cpp` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlStringUtil import *  # noqa: F403 (it is fine)


def GetByte(pwcText) -> "RwUInt32":
    if wcscmp(pwcText, L"") == 0:
        return 0

    char *pcFirst, *pcNext
    acBuffer = ""

    memset(acBuffer, 0, 256)
    WideCharToMultiByte(GetACP(), 0, pwcText, -1, acBuffer, 256, None, None)

    pcFirst = pcNext = acBuffer

    while strcmp(pcNext, "") != 0:
        pcNext = CharNextExA(GetACP(), pcNext, 0)

    return (pcNext - pcFirst)


def GetNumberLength(iNumber) -> "RwInt32":
    acBuffer = ""

    _itoa_s(iNumber, acBuffer, 10)

    return strlen(acBuffer)

def GetNumberLength(uiNumber) -> "RwInt32":
    acBuffer = ""

    _ultoa_s(uiNumber, acBuffer, 10)

    return strlen(acBuffer)

def MakeStr(pcText, *args) -> "char":
    acBuffer = [None] * 1024  # was char[1024]

    ZeroMemory(acBuffer, 1024)

    va: "va_list" = None
    va_start(va, pcText)

    vsprintf_s(acBuffer, pcText, va)

    va_end(va)

    return acBuffer

def StringTokenize(vecstrOutToken, strText, strDelimiters) -> None:
    lastPos = strText.find_first_not_of(strDelimiters, 0)
    pos = strText.find_first_of(strDelimiters, lastPos)

    while str.npos != pos or str.npos != lastPos:
        vecstrOutToken.push_back(strText.substr(lastPos, pos - lastPos))

        lastPos = strText.find_first_not_of(strDelimiters, pos)
        pos = strText.find_first_of(strDelimiters, lastPos)

def StringReplace(strText, strDest, strReplace) -> "str":
    strResult = strText
    pos = 0
    offset = 0
    lenDest = strDest.size()
    lenReplace = strReplace.size()

    while (pos = strResult.find(strDest, offset)) != str.npos:
        strResult.replace(strResult.begin() + pos, strResult.begin() + pos + lenDest, strReplace)
        offset = pos + lenReplace
    return strResult
