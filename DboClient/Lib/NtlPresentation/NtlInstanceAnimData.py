# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceAnimData.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceAnimData.cpp` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlInstanceAnimData import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)

def Create(self, pTypeAnimTable) -> None:
    m_pTypeAnimTable = pTypeAnimTable

def Destroy(self) -> None:
    stAnimMapIT = m_mapInstanceAnim.begin()
    endAnimMapIT = m_mapInstanceAnim.end()
    while True:  # was: for(;stAnimMapIT != endAnimMapIT;)  TODO(snake): figure out what this loop does
        pInstanceAnimData = stAnimMapIT.second
        if pInstanceAnimData != None:
            if pInstanceAnimData.pResource:
                CNtlPLResourceManager.GetInstance().UnLoad(pInstanceAnimData.pResource)
                pInstanceAnimData.pResource = None

            NTL_DELETE( pInstanceAnimData )
        stAnimMapIT += 1

    m_mapInstanceAnim.clear()

def Get(self, uiKey) -> "SInstanceAnimData":
    NTL_ASSERTE(m_pTypeAnimTable)
    if m_pTypeAnimTable == None:
        return None

    pTypeAnimData = m_pTypeAnimTable.Get(uiKey)
    if pTypeAnimData == None:
        return None

    pInstanceAnimData = None
    if m_mapInstanceAnim.find( uiKey ) == m_mapInstanceAnim.end():
        pAnimData = Add( uiKey)
        pAnimData.pTypeAnimData = pTypeAnimData
        pInstanceAnimData = pAnimData
    else:
        pInstanceAnimData = m_mapInstanceAnim[uiKey]
        pInstanceAnimData.pTypeAnimData = pTypeAnimData

    NTL_ASSERTE(pInstanceAnimData)
    if pInstanceAnimData == None:
        return None

    if pInstanceAnimData.pResource and (pInstanceAnimData.pTypeAnimData.m_bReLoad):
        return pInstanceAnimData
    else:
        if pInstanceAnimData.pTypeAnimData == None:
            return None

        strAnimFileName: "str" = None
        strAnimFileName += m_pTypeAnimTable.GetAnimPath()
        strAnimFileName += *m_pTypeAnimTable.GetFileName(uiKey)

        if pInstanceAnimData.pResource:
            CNtlPLResourceManager.GetInstance().UnLoad(pInstanceAnimData.pResource)

        pInstanceAnimData.pResource = CNtlPLResourceManager.GetInstance().LoadAnimation(strAnimFileName.c_str())
        if pInstanceAnimData.pResource:
            pInstanceAnimData.pTypeAnimData.m_bReLoad = True
            return pInstanceAnimData

        return None

def Add(self, uiKey) -> "SInstanceAnimData":
    NTL_ASSERTE(m_mapInstanceAnim.find( uiKey ) == m_mapInstanceAnim.end())

    #Since Instance Data is generated dynamically, it is changed to FreeList.
    pInstanceAnimData = NTL_NEW SInstanceAnimData
    m_mapInstanceAnim[uiKey] = pInstanceAnimData

    return m_mapInstanceAnim[uiKey]
