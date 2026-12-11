# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlAnimChannel.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlAnimChannel.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlAnimChannel import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

#
# AnimChannel를 생성
# \param pBaseHierarchy 미리 생성된 BaseHierarchy
# \return 성공 유무
def Create(self, pBaseHierarchy) -> "RwBool":
    NTL_FUNCTION("CNtlAnimChannel::Create()")
    NTL_ASSERTE(pBaseHierarchy != None)
    NTL_ASSERTE(pBaseHierarchy.currentAnim.pCurrentAnim != None)
    if pBaseHierarchy == None or pBaseHierarchy.currentAnim.pCurrentAnim == None:
        NTL_RETURN(False)

    m_pHierarchy = RpHAnimHierarchyCreateFromHierarchy( pBaseHierarchy, RpHAnimHierarchyGetFlags(pBaseHierarchy), pBaseHierarchy.currentAnim.maxInterpKeyFrameSize)

    NTL_ASSERTE(m_pHierarchy)
    if m_pHierarchy == None:
        NTL_RETURN(False)

    #Default Anim이 없으면 AddTogether 연산시 에러가 난다.
    RpHAnimHierarchySetCurrentAnim( m_pHierarchy, pBaseHierarchy.currentAnim.pCurrentAnim)

    NTL_RETURN(True)

#
# Animation Update
# \return 성공 유무
def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlAnimChannel::Update")
    RpHAnimHierarchyAddAnimTime(m_pHierarchy, fElapsed)
    NTL_RETURN(True)

#
# Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CNtlAnimChannel::Update")
    if m_pHierarchy:
        RpHAnimHierarchyDestroy(m_pHierarchy)
        m_pHierarchy = None

    NTL_RETURNVOID()

#
# AnimChannel의 Hierarchy를 얻어온다.
# \return RpHAnimHierarchy
def GetHierarchy(self) -> "RpHAnimHierarchy":
    NTL_ASSERTE(m_pHierarchy != None)
    return m_pHierarchy

#
# Animation Data를 적용을 한다.
# \param
# \return RpHAnimHierarchy
def SetAnimData(self, pInstanceAnimData) -> None:
    NTL_ASSERTE(pInstanceAnimData)
    NTL_ASSERTE(pInstanceAnimData.pResource)

    m_pAnimData = pInstanceAnimData
    RpHAnimHierarchySetCurrentAnim(m_pHierarchy, pInstanceAnimData.pResource.GetAnimation())

def GetAnimData(self) -> "SInstanceAnimData":
    NTL_ASSERTE(m_pAnimData)
    return m_pAnimData
