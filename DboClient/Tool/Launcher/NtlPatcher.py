# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlPatcher.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/NtlPatcher.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlPatcher import *  # noqa: F403 (it is fine)

CNtlPatcher *CNtlPatcher.s_pInstance = None

def __del__(self):
    Destroy()

def Destroy(self) -> None:
    list.iterator it
    for it in range(m_listCallBack.begin(), m_listCallBack.end()):
        pCurrWidget = *it
        if pCurrWidget:
            del pCurrWidget
            pCurrWidget = None
    m_listCallBack.clear()

def UnLinkEvent(self, handle) -> None:
    pWidget = CNtlCallbackParam2(handle)

    list.iterator it
    for it in range(m_listCallBack.begin(), m_listCallBack.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            del pCurrWidget
            pCurrWidget = None

            m_listCallBack.erase(it)
            break

def SendEvent(self, uiEventID, pParam) -> None:
    list.iterator it
    for it in range(m_listCallBack.begin(), m_listCallBack.end()):
        (*it).Call(uiEventID, pParam)
