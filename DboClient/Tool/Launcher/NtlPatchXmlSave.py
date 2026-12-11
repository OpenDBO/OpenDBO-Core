# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlPatchXmlSave.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/NtlPatchXmlSave.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlPatchXmlSave import *  # noqa: F403 (it is fine)
from comutil import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pElemRoot = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SaveCurVersion(self, pszClientVersion, pszDate, pszLauncherVersion, pszFullPathFileName) -> "BOOL":
    #읽기 전용이면 쓰기로 바꾼다.
    SetFileAttributes(pszFullPathFileName, 4)

    Create()

    pPI = None

    m_pXMLDocument.createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)

    if not pPI:
        return False

    m_pXMLDocument.appendChild(pPI, None)

    m_pXMLDocument.createElement(L"Version", m_pElemRoot)
    if not m_pElemRoot:
        return False

    pElemClientVersion = None
    pElemLauncherVersion = None

    m_pXMLDocument.createElement(L"Client", pElemClientVersion)
    m_pXMLDocument.createElement(L"Launcher", pElemLauncherVersion)

    pElemClientVersion.setAttribute(L"Ver", pszClientVersion)
    pElemClientVersion.setAttribute(L"Date", pszDate)

    pElemLauncherVersion.setAttribute(L"Ver", pszLauncherVersion)

    m_pElemRoot.appendChild(pElemClientVersion, None)
    m_pElemRoot.appendChild(pElemLauncherVersion, None)

    m_pXMLDocument.appendChild(m_pElemRoot, None)

    hr = m_pXMLDocument.save(pszFullPathFileName)

    if hr != S_OK:
        return False

    return True
