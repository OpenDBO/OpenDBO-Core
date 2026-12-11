# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/OccluderProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/OccluderProxy.cpp` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlOccluderManager import *  # noqa: F403 (it is fine)

from OccluderProxy import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pOccluderProxyData = None

    m_fOccluderQueryTime = RwRealMAXVAL
    m_uiOccluderTestNum = 0

def __del__(self):
    NTL_ARRAY_DELETE(m_pOccluderProxyData)

def CreateOccluderProxy(self, fOccluderQueryTime, uiTestNum) -> "RwBool":
    m_uiOccluderTestNum = uiTestNum
    m_fOccluderQueryTime = fOccluderQueryTime

    if m_uiOccluderTestNum:
        m_pOccluderProxyData = NTL_NEW SOCCLDER_PROXY_DATA[m_uiOccluderTestNum]
        for i in range(0, m_uiOccluderTestNum):
            m_pOccluderProxyData[i].pPLOccluder = None
            m_pOccluderProxyData[i].eOccluderProxyState = EOCCLUDER_CHECK
            m_pOccluderProxyData[i].fOccluderQueryUpdateTime = m_fOccluderQueryTime

    return True

def DestroyOccluderProxy(self) -> None:
    CNtlOccluderManager.GetInstance().UnRegisterProxyInOccluder(self)

    m_fOccluderQueryTime = RwRealMAXVAL
    m_uiOccluderTestNum = 0

    NTL_ARRAY_DELETE(m_pOccluderProxyData)

def OccluderQuery(self, eType, eFlag, pData, uiTestCnt) -> "RwBool":
    if m_fOccluderQueryTime == RwRealMAXVAL or m_uiOccluderTestNum <= uiTestCnt:
        return False

    return CNtlOccluderManager.GetInstance().OccluderQuery(self, eType, eFlag, pData, uiTestCnt)
