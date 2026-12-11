# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemUVTimeLine.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemUVTimeLine.cpp` (505 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLItemUVTimeLine import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pEnvTex = None

def __del__(self):
    RwTextureDestroy(m_pEnvTex)
    m_vecTBN.clear()

def SetActiveController(self, _pCurController, _UpgradeIdx) -> "VOID":
    NTL_DELETE(_pCurController)

    # 	switch(_UpgradeIdx)
    # 	{
    # 	case 3:
    # 		_pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade03Lvl;	break;
    # 	case 4:
    # 		_pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade04Lvl;	break;
    # 	}
    if _UpgradeIdx >= ITEM_GRADE_1 and _UpgradeIdx <= ITEM_GRADE_4:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade01Lvl
    elif _UpgradeIdx >= ITEM_GRADE_5 and _UpgradeIdx <= ITEM_GRADE_6:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade02Lvl
    elif _UpgradeIdx >= ITEM_GRADE_7 and _UpgradeIdx <= ITEM_GRADE_8:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade03Lvl
    elif _UpgradeIdx >= ITEM_GRADE_9 and _UpgradeIdx <= ITEM_GRADE_10:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade04Lvl
    elif _UpgradeIdx >= ITEM_GRADE_11 and _UpgradeIdx <= ITEM_GRADE_12:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade05Lvl
    elif _UpgradeIdx == ITEM_GRADE_13:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade06Lvl
    elif _UpgradeIdx == ITEM_GRADE_14:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade07Lvl
    elif _UpgradeIdx == ITEM_GRADE_15:
        _pCurController = NTL_NEW CNtlPLItemEMUV_Upgrade08Lvl


    if _pCurController:
        _pCurController.m_ID = _UpgradeIdx
        _pCurController.m_CurTBNAccumulatedTime = 0.0
        _pCurController.m_CurTBNIdx = 0
        _pCurController.m_CurEMUVRefresh = True

        RwMatrix TmpTexMat =

        _pCurController.m_TexMat = TmpTexMat

def __init__(self):
    m_UVSpeed = 0.85
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_01", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [ 0.5, 0.3, 0.8, 2.0 ]

    for i in range(0, dEMUV_UPGRADE01LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]
        sCurTBN._Vision = not (i % 2)
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE01LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)

def __init__(self):
    m_UVSpeed = 0.9
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_02", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [ 1.0, 0.5, 3.0, 5.0, 2.0, 1.0 ]

    for i in range(0, dEMUV_UPGRADE02LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]
        sCurTBN._Vision = not (i % 2)
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE02LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)

def __init__(self):
    m_UVSpeed = 0.92
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_03", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [ 1.0 ]

    for i in range(0, dEMUV_UPGRADE03LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]
        sCurTBN._Vision = 1
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE03LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)

def __init__(self):
    m_UVSpeed = 0.95
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_04", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [ 1.0 ]

    for i in range(0, dEMUV_UPGRADE04LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]
        sCurTBN._Vision = 1
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE04LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)

def __init__(self):
    m_UVSpeed = 0.95
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_05", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [ 1.0 ]

    for i in range(0, dEMUV_UPGRADE05LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]
        sCurTBN._Vision = 1
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE05LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)

def __init__(self):
    m_UVSpeed = 1.0
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_06", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [ 1.0 ]

    for i in range(0, dEMUV_UPGRADE06LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]
        sCurTBN._Vision = 1
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE06LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)

def __init__(self):
    m_UVSpeed = 1.25
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_07", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [1.0]

    for i in range(0, dEMUV_UPGRADE07LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]
        sCurTBN._Vision = 1
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE07LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)

def __init__(self):
    m_UVSpeed = 1.5
    m_pEnvTex = CNtlPLResourceManager.GetInstance().LoadTexture("IK_ITM_W_G_08", ".\\texture\\effect\\")

    sCurTBN: "sTIME_BLOCK_NODE" = None
    TLTbl = [5.0]

    for i in range(0, dEMUV_UPGRADE08LVL_TBN_NUM):
        sCurTBN._TimeDelay = TLTbl[i]  #TLTbl[i]
        sCurTBN._Vision = 1
        m_vecTBN.push_back(sCurTBN)

def Update(self, _ElapsedTime) -> "VOID":
    m_CurTBNAccumulatedTime += _ElapsedTime

    if m_CurTBNAccumulatedTime > m_vecTBN[m_CurTBNIdx]._TimeDelay:
        m_CurTBNIdx += 1
        if m_CurTBNIdx == dEMUV_UPGRADE08LVL_TBN_NUM:
            m_CurTBNIdx = 0

        # just ignore the over time which would give us more flexible random time
        m_CurTBNAccumulatedTime = 0.0

        m_CurEMUVRefresh = m_vecTBN[m_CurTBNIdx]._Vision

    if m_CurEMUVRefresh:
        RwMatrix TmpTexMat =

        m_TexMat = TmpTexMat

        m_CurEMUVRefresh = False

    if m_vecTBN[m_CurTBNIdx]._Vision:
        m_TexMat.pos.y += (m_UVSpeed * _ElapsedTime)
