# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharPerfController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharPerfController.cpp` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobCharPerfController import *  # noqa: F403 (it is fine)

from NtlTimer import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)


RwReal CNtlSobCharPerfController.s_fStandFrame = 5.
RwReal CNtlSobCharPerfController.s_fRemainIntervalFrame = 0.5
RwReal CNtlSobCharPerfController.s_fIncRenderCharPerSec = 10.
RwReal CNtlSobCharPerfController.s_fDecRenderCharPerSec = 10.
RwReal CNtlSobCharPerfController.s_fMinRenderChar = 20.


def __init__(self):
    m_fCurRenderCnt = s_fMinRenderChar

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsedTime) -> None:
    if None == GetNtlSLGlobal().GetSobAvatar():
        return

    JudgementRenderCounter( fElapsedTime )

    UpdateVisibility( fElapsedTime )

def SobCreate(self, pSobObj) -> None:
    if pSobObj and pSobObj.GetClassID() == SLCLASS_PLAYER:
        sEntity: "sPerfEntity" = None
        sEntity.pSobObj = pSobObj
        sEntity.pEffect = None
        m_defSobPCList[pSobObj] = sEntity

def SobDelete(self, pSobObj) -> None:
    if pSobObj:
        it = m_defSobPCList.find( pSobObj )
        if it != m_defSobPCList.end():
            sEntity = it.second

            if sEntity.pEffect:
                sEntity.pSobObj.GetSobProxy().RemoveVisualSystemEffectAlpha( sEntity.pEffect )
                sEntity.pEffect = None

            m_defSobPCList.erase( it )

def Destroy(self) -> None:
    it = m_defSobPCList.begin()
    while True:  # was: for(; it != m_defSobPCList.end(); ++it)  TODO(snake): figure out what this loop does
        sEntity = it.second

        if sEntity.pEffect:
            sEntity.pSobObj.GetSobProxy().RemoveVisualSystemEffectAlpha( sEntity.pEffect )
            sEntity.pEffect = None

    m_defSobPCList.clear()

def JudgementRenderCounter(self, fElapsedTime) -> None:
    fEverFPS = CNtlTimer.GetFps()

    if s_fStandFrame + s_fRemainIntervalFrame < fEverFPS:
        m_fCurRenderCnt += s_fIncRenderCharPerSec * fElapsedTime
    elif s_fStandFrame - s_fRemainIntervalFrame > fEverFPS:
        m_fCurRenderCnt -= s_fDecRenderCharPerSec * fElapsedTime

    m_fCurRenderCnt = ( m_fCurRenderCnt < s_fMinRenderChar ? s_fMinRenderChar : ( m_fCurRenderCnt > m_defSobPCList.size() ? m_defSobPCList.size() : m_fCurRenderCnt ) )

def UpdateVisibility(self, fElapsedTime) -> None:
    m_fVisibleResetTime -= fElapsedTime

    if m_fVisibleResetTime > 0.:
        return

    m_fVisibleResetTime = VISIBLE_RESET_TIME

    vAvatarPos = GetNtlSLGlobal().GetSobAvatar().GetPosition(); vAvatarPos.y = 0.

    std.multimap< RwReal, sPerfEntity* > mmapdef_SortList

    for t in :iterator it = m_defSobPCList.begin(); it != m_defSobPCList.end(); it += 1:
        sEntity = it.second

        #if ( NULL == sEntity.pEffect )
        #{
        #	sEntity.pEffect = sEntity.pSobObj->GetSobProxy()->AddVisualSystemEffectAlphaBlend( 0.f, 0.f, TRUE, TRUE );
        #}

        vDestPos = sEntity.pSobObj.GetPosition(); vDestPos.y = 0.

        fSDist = (vAvatarPos.x - vDestPos.x) * (vAvatarPos.x - vDestPos.x) + (vAvatarPos.z - vDestPos.z) * (vAvatarPos.z - vDestPos.z)

        mmapdef_SortList.insert( std.multimap< RwReal, sPerfEntity* >.value_type( fSDist, it.second ) )

    nRenderCnt = m_fCurRenderCnt

    std.multimap< RwReal, sPerfEntity* >.iterator itSort = mmapdef_SortList.begin()

    while True:  # was: for(; itSort != mmapdef_SortList.end(); ++itSort, --nRenderCnt)  TODO(snake): figure out what this loop does
        pEntity = itSort.second

        if nRenderCnt > 0:
            if pEntity.pEffect:
                pEntity.pSobObj.GetSobProxy().RemoveVisualSystemEffectAlpha( pEntity.pEffect )
                pEntity.pEffect = None
        else:
            if None == pEntity.pEffect:
                pEntity.pEffect = pEntity.pSobObj.GetSobProxy().AddVisualSystemEffectAlphaBlend( 0., 0., True, True )
