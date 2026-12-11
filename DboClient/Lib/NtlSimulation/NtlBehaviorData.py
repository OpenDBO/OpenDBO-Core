# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorData.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorData.cpp` (471 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlBehaviorDef import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pPrev = None
        m_pNext = None
        m_fTime = 0.0

def __del__(self):
    Remove(self)

def Add(self, pSeq) -> None:
    pNextSeq = GetNext()
    if pNextSeq:
        pSeq.SetNext(pNextSeq)
        pNextSeq.SetPrev(pSeq)

    SetNext(pSeq)
    pSeq.SetPrev(self)

def Remove(self, pSeq) -> None:
    pPrevSeq = pSeq.GetPrev()
    pNextSeq = pSeq.GetNext()

    if pPrevSeq:
        pPrevSeq.SetNext(pNextSeq)

    if pNextSeq:
        pNextSeq.SetPrev(pPrevSeq)

def SetPrev(self, pSeq) -> None:
    m_pPrev = CNtlTimeSequence(pSeq)

def GetPrev(self) -> "CNtlTimeSequence":
    return m_pPrev

def SetNext(self, pSeq) -> None:
    m_pNext = CNtlTimeSequence(pSeq)

def GetNext(self) -> "CNtlTimeSequence":
    return m_pNext

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    RwReal CNtlDistTimeSequence.m_fCurrDist = 0.0
RwReal CNtlDistTimeSequence.m_fOldDist = 0.0
RwReal CNtlDistTimeSequence.m_fDeltaDist = 0.0
RwBool CNtlDistTimeSequence.m_bCalcOld = False
RwInt32 CNtlDistTimeSequence.m_iOldTimeNode = 0

def __init__(self):
    m_fDist = 0.0
    m_fTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetDistance(self, fDist) -> None:
    m_fDist = fDist

def GetDistance(self) -> "RwReal":
    return m_fDist

def RecursiveData(self, fTime) -> "RwReal":
    pNext = CNtlDistTimeSequence(m_pNext)

    if pNext == None and fTime >= m_fTime:
        return m_fDist
    else:
        if fTime > m_fTime:
            return pNext.RecursiveData(fTime)
        else:
            pPrev = CNtlDistTimeSequence(m_pPrev)
            fPrevDist = 0.0
            fPrevTime = 0.0

            if pPrev:
                fPrevDist = pPrev.GetDistance()
                fPrevTime = pPrev.GetTime()

            fDeltaDist = m_fDist - fPrevDist
            fDeltaTime = m_fTime - fPrevTime

            return fPrevDist + (fDeltaDist/fDeltaTime)*(fTime-fPrevTime)

def RecursiveDeltaData(self, fOldTime, fCurrTime) -> "RwReal":
    pNext = CNtlDistTimeSequence(m_pNext)
    pPrev = CNtlDistTimeSequence(m_pPrev)

    fPrevDist = 0.0
    fPrevTime = 0.0

    if pPrev:
        fPrevDist = pPrev.GetDistance()
        fPrevTime = pPrev.GetTime()

    fDeltaDist = m_fDist - fPrevDist
    fDeltaTime = m_fTime - fPrevTime

    if fOldTime <= m_fTime:
        if not m_bCalcOld:
            m_fOldDist = (fDeltaDist/fDeltaTime)*(fOldTime-fPrevTime)
            m_bCalcOld = True

    if pNext == None and fCurrTime >= m_fTime:
        if m_bCalcOld:
            if m_iOldTimeNode == 0:
                m_fDeltaDist += fDeltaDist - m_fOldDist
            else:
                m_fDeltaDist += fDeltaDist
        else:
            return 0.0
    else:
        if fCurrTime > m_fTime:
            if m_bCalcOld:
                if m_iOldTimeNode == 0:
                    m_fDeltaDist += fDeltaDist - m_fOldDist
                else:
                    m_fDeltaDist += fDeltaDist

                m_iOldTimeNode += 1

            return pNext.RecursiveDeltaData(fOldTime, fCurrTime)
        else:
            fCurrDist = (fDeltaDist/fDeltaTime)*(fCurrTime-fPrevTime)
            if m_iOldTimeNode == 0:
                m_fDeltaDist += fCurrDist - m_fOldDist
            else:
                m_fDeltaDist += fCurrDist

            return m_fDeltaDist

    return m_fDeltaDist

def GetData(self, fTime) -> None:
    m_fCurrDist = RecursiveData(fTime)

    return &m_fCurrDist

def GetDeltaData(self, fPrevTime, fCurrTime) -> None:
    m_fDeltaDist = 0.0
    m_bCalcOld = False
    m_iOldTimeNode = 0
    m_fDeltaDist = RecursiveDeltaData(fPrevTime, fCurrTime)

    return &m_fDeltaDist

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    CNtl2DTimeSequence.S2DDist CNtl2DTimeSequence.m_sCurrDist

def __init__(self):
    m_sDist.fX = 0.0
    m_sDist.fY = 0.0
    m_fTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def RecursiveData(self, fTime) -> "CNtl2DTimeSequence.S2DDist":
    pNext = CNtl2DTimeSequence(m_pNext)

    if pNext == None and fTime >= m_fTime:
        return m_sDist
    else:
        if fTime > m_fTime:
            return pNext.RecursiveData(fTime)
        else:
            pPrev = CNtl2DTimeSequence(m_pPrev)
            sPrev2dDist = [ 0.0, 0.0 ]
            fPrevTime = 0.0

            if pPrev:
                sPrev2dDist = pPrev.GetDistance()
                fPrevTime = pPrev.GetTime()

            s2dDeltaDist: "S2DDist" = None
            s2dDeltaDist.fX = m_sDist.fX - sPrev2dDist.fX
            s2dDeltaDist.fY = m_sDist.fY - sPrev2dDist.fY
            fDeltaTime = m_fTime - fPrevTime

            s2dDeltaDist.fX = sPrev2dDist.fX + (s2dDeltaDist.fX/fDeltaTime)*(fTime-fPrevTime)
            s2dDeltaDist.fY = sPrev2dDist.fY + (s2dDeltaDist.fY/fDeltaTime)*(fTime-fPrevTime)

            return s2dDeltaDist

def SetDistance(self, fDistX, fDistY) -> None:
    m_sDist.fX = fDistX
    m_sDist.fY = fDistY

def GetDistance(self) -> "CNtl2DTimeSequence.S2DDist":
    return m_sDist

def GetData(self, fTime) -> None:
    m_sCurrDist = RecursiveData(fTime)
    return &m_sCurrDist

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):

    RwV3d CNtl3DTimeSequence.m_svCurrData = ZeroAxis

def __init__(self):
    m_vData = ZeroAxis

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetData(self, fTime) -> None:
    m_svCurrData = RecursiveData(fTime)
    return &m_svCurrData

def RecursiveData(self, fTime) -> "RwV3d":
    pNext = CNtl3DTimeSequence(m_pNext)

    if pNext == None and fTime >= m_fTime:
        return m_vData
    else:
        if fTime > m_fTime:
            return pNext.RecursiveData(fTime)
        else:
            pPrev = CNtl3DTimeSequence(m_pPrev)
            vPrevData = ZeroAxis
            fPrevTime = 0.0

            if pPrev:
                vPrevData = pPrev.GetHaveData()
                fPrevTime = pPrev.GetTime()

            fDeltaTime = (fTime - fPrevTime) / (m_fTime - fPrevTime)
            return CNtlMath.Interpolation(vPrevData, m_vData, fDeltaTime)

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):
    def DEFINITION_MEMORY_POOL(arg0):






        #//////////////////////////////////////////////////////////////////////////
        #  des : // actor A function related to coordinate correction
        #  ------------------------------------------------------------------------
        #  paramater :
        #  \param1 : actor
        #  \param2 : 보정할 위치
        #//////////////////////////////////////////////////////////////////////////

        def Behavior_AdjustPositionJumping(pActor, pTarLoc) -> None:
            #
            # RwV3d vPos, vTarPos, vSub;
            #
            # vPos = pActor->GetPosition();
            # vPos.y = 0.0f;
            # CNtlMath::MathRwV3dAssign(&vTarPos, pTarLoc->x, 0.0f, pTarLoc->z);
            #
            # RwV3dSubMacro(&vSub, &vTarPos, &vPos);
            # RwReal fLen = RwV3dLength(&vSub);
            # if(fLen >= NTL_POSITION_JUMPING_LIMIT)
            # {
            # GetSceneManager()->GetWorldHeight(&vTarPos, vTarPos.y);
            # pActor->SetPosition(&vTarPos);
            # }

            vPos: "RwV3d" = None
            RwV3dAssignMacro(vPos, pTarLoc)

            if pActor.GetClassID() == SLCLASS_VEHICLE:
                vCurDir = pActor.GetDirection()
                vCurPos = pActor.GetPosition()

                RwV3d vResultDir, vResultPos
                Logic_GetWorldSlop( pActor, vCurPos, vCurDir, pActor.GetSobProxy().GetPLEntityDepth() / 2., vResultPos, vResultDir, 10., 10. )

                pActor.SetDirection( vCurDir )
                pActor.SetPosition( vCurPos )
            else:
                sHStuff: "SWorldHeightStuff" = None
                Logic_GetWorldHeight(pActor, vPos, sHStuff)

                if pActor.IsAirMode() == False:
                    vPos.y = sHStuff.fFinialHeight

                pActor.SetPosition(vPos)


def __del__(self):
    Clear()

def Clear(self) -> None:
    NTL_DELETE(m_pMoveSyncCurr)

    for each(SNtlEventSobMoveSync* pEvent in m_MoveSyncQ)
        NTL_DELETE(pEvent)
    m_MoveSyncQ.clear()

def Next(self) -> "SNtlEventSobMoveSync":
    NTL_DELETE(m_pMoveSyncCurr)

    if not m_MoveSyncQ.empty():
        m_pMoveSyncCurr = Pop()
    else:
        m_pMoveSyncCurr = None

    return m_pMoveSyncCurr

def Pop(self) -> "SNtlEventSobMoveSync":
    if m_MoveSyncQ.empty():
        return None

    pPopEvent = m_MoveSyncQ.front()
    m_MoveSyncQ.pop_front()

    return pPopEvent
