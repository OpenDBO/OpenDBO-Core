# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDNController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDNController.cpp` (177 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)


def __init__(self, fBeginTime, fDurationTime, ucStartValue, ucFinishValue, fBlendFactor, pController):
    m_fBeginTime = fBeginTime
    m_fDurationTime = fDurationTime
    m_ucStartValue = ucStartValue
    m_ucFinishValue = ucFinishValue
    m_fCurrentTime = 0
    m_fBlendFactor = fBlendFactor
    m_bCurrentStart = False
    m_pController = pController

def __init__(self, fBeginTime, fDurationTime, ucFinishValue, fBlendFactor, pController):
    m_fBeginTime = fBeginTime
    m_fDurationTime = fDurationTime

    m_ucFinishValue = ucFinishValue
    m_fCurrentTime = 0
    m_fBlendFactor = fBlendFactor
    m_bCurrentStart = True
    m_pController = pController

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def IsFinished(self, arg1) -> "RwBool":
    if m_fCurrentTime > m_fBeginTime + m_fDurationTime:
        return True
    else:
        return False

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    if m_fCurrentTime < m_fBeginTime:
        return NOT_START

    if m_bCurrentStart:
        m_bCurrentStart = False
        m_ucStartValue = m_pController.GetLastValue()

    fFactor = ( m_fCurrentTime - m_fBeginTime ) / m_fDurationTime

    if fFactor > 1.0:
        fFactor = 1.0

    return ( ( ( 1 - fFactor ) * m_ucStartValue ) + ( fFactor * m_ucFinishValue ) )

def __init__(self, arg1):
    m_ucLastValue = 0
    m_bSetDNEffect = False

def __del__(self, arg1):
    DeleteInstance()

def CreateInstance(self, arg1) -> "RwBool":
    return True

def DeleteInstance(self, arg1) -> "VOID":
    ClearNodes()

def GetInstance(self, arg1) -> "CNtlDNController":
    Instance: "CNtlDNController" = None
    return &Instance

def AddDNNode(self, fBeginTime, fDurationTime, ucStartValue, ucFinishValue, fBlendFactor=1.0 */) -> "VOID":
    m_listDNNode.push_back( NTL_NEW CDNNode( fBeginTime, fDurationTime, ucStartValue, ucFinishValue, fBlendFactor, self ) )

def AddDNNodeCurrentStart(self, fBeginTime, fDurationTime, ucFinishValue, fBlendFactor=1.0 */) -> "VOID":
    m_listDNNode.push_back( NTL_NEW CDNNode( fBeginTime, fDurationTime, ucFinishValue, fBlendFactor, self ) )

def AddDNNodeCurrentEnd(self, fBeginTime, fDurationTime, ucStartValue, fBlendFactor=1.0 */) -> "VOID":
    m_listDNNode.push_back( NTL_NEW CDNNode( fBeginTime, fDurationTime, ucStartValue, m_ucLastValue, fBlendFactor, self ) )

def Update(self, fElapsedTime) -> "VOID":
    def NTL_SPROFILE(Update):

        if m_listDNNode.size() <= 0:
            # 살아 있는 Node가 없더라고, 현재 DNEffect가 적용된 상태(현재 DNValue가 0이 아닌 상태)에서는
            # DN Effect가 적용되었다고 판단한다. (2007.7.12 by agebreak)
            if m_ucLastValue == 0:
                m_bSetDNEffect = False

            def NTL_RPROFILE_VOID():
                pass  # TODO(snake): port the rest of this

        fCumulatedFactor = 0.0
    fCumulatedValue = 0.0
    m_bSetDNEffect = False

    while True:  # was: for(DNLIST_IT it = m_listDNNode.begin() ; it != m_listDNNode.end() ;)  TODO(snake): figure out what this loop does
        pNode = (*it)
        nResult = pNode.Update( fElapsedTime )

        if nResult != CDNNode.NOT_START:
            fCumulatedFactor+= pNode.GetBlendFactor()
            fCumulatedValue += nResult * pNode.GetBlendFactor()
            m_bSetDNEffect = True

            if pNode.IsFinished():
                NTL_DELETE( *it )
                it = m_listDNNode.erase( it )
            else:
                it += 1
        else:
            it += 1
            continue

    if m_bSetDNEffect:
        m_ucLastValue = ( fCumulatedValue / fCumulatedFactor )
        pWorldEntity = CNtlPLVisualManager( GetSceneManager() ).GetWorld()
        pWorldEntity.SetDNEffect( m_ucLastValue )

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def ClearNodes(self, arg1) -> "VOID":
        it: "DNLIST_IT" = None

        for it in range(m_listDNNode.begin(), m_listDNNode.end()):
            NTL_DELETE( *it )

        m_listDNNode.clear()
