# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLUVAnim.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLUVAnim.cpp` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlEffectAPI import *  # noqa: F403 (it is fine)
from NtlPLUVAnim import *  # noqa: F403 (it is fine)
from NtlTimer import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_fUVAnimTime(1.0f)
    m_pUvAnimDict = None
    m_pAnimationMaterialList = None

def __del__(self):
    Destory()

def Destory(self) -> None:
    if m_pAnimationMaterialList != None:
        rwSListDestroy(m_pAnimationMaterialList)
        m_pAnimationMaterialList = None

    if m_pUvAnimDict != None:
        RtDictDestroy(m_pUvAnimDict)
        m_pUvAnimDict = None

    m_fUVAnimTime = 1.0


#
# uva파일로 부터 UVAnim을 생성하여 Clump에 적용한다.
# \param szUVFileName 적용할 uvAnim 파일경로 (*.uva)
# \param pClump UVAnim을 적용할 Clump 객체
# return 성공 유무
def Create(self, szUVFileName, pClump) -> "RwBool":
    if not szUVFileName or not pClump:
        return False

    if m_pUvAnimDict:
        Destory()

    m_pUvAnimDict = UVAnimDictLoad(szUVFileName)
    if not m_pUvAnimDict:
        return False

    RtDictSchemaSetCurrentDict(RpUVAnimGetDictSchema(), m_pUvAnimDict)

    m_pAnimationMaterialList = rwSListCreate(len(RpMaterial*), rwID_NAOBJECT)
    API_AddAnimatedMaterialsList(m_pAnimationMaterialList, pClump)

    return True

def Create(self, szUVFileName) -> "RwBool":
    if m_pUvAnimDict:
        Destory()

    m_pUvAnimDict = UVAnimDictLoad(szUVFileName)
    if not m_pUvAnimDict:
        return False


    # NOTE: 화면에 서로다른 UVAnim이 적용된 Object가 두개이상있을때. 문제가 있지 않을까?
    # 차후에 결과를 보고, 문제가 있으면 수정한다.
    # DIct객체에 Entry(RpUVAnim*)를 추가하는 형태로 변경이 필요할지도 모르겠다.
    RtDictSchemaSetCurrentDict(RpUVAnimGetDictSchema(), m_pUvAnimDict)

    return True

def SetClump(self, pClump) -> "RwBool":
    m_pAnimationMaterialList = rwSListCreate(len(RpMaterial*), rwID_NAOBJECT)
    API_AddAnimatedMaterialsList(m_pAnimationMaterialList, pClump)

    return True

def Update(self, fElapsedTime) -> None:
    if not m_pAnimationMaterialList:
        return

    #API_MaterialsInterpolatorsAddAnimTime(m_pAnimationMaterialList, fElapsedTime * m_fUVAnimTime);

    # 복수개의 Clump에 Material이 공통적으로 적용이되기 때문에, AddTime이 아닌 SetCurrentTime을 적용한다.
    API_MaterialsInterpolatorsSetCurrentTime(m_pAnimationMaterialList, CNtlTimer.GetAppTime() * m_fUVAnimTime)

    API_MaterialsAnimApply(m_pAnimationMaterialList)

#
# *.uva 파일을 로드한다.
# \param strFullName uva파일경로
# return uva파일을 로드한 RtDict 객체
def UVAnimDictLoad(self, strFullName) -> "RtDict":
    return API_PL_LoadUVAnimDict(strFullName)
