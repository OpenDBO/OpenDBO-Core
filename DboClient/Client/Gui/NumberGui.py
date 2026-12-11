# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NumberGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/NumberGui.cpp` (337 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dMAX_NUMBER_ABS = 0xffffffff


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_byHoriDirection(ND_LEFT)
    ,m_byVertDirection(NVD_TOP)
,m_iNumGap(0)
,m_byCurCipher(0)
,m_i64Number(dMAX_NUMBER_ABS)
    m_ParentPos.x = 0
    m_ParentPos.y = 0
    m_EffectRate.pCallback = None

def __del__(self):
    Destroy()

def Create(self, byHoriAlign=NCA_LEFT */, byVertAlign=NVD_TOP */, iNumGap=0 */, byFlag=dNCFLAG_NONE */, byRemainCipher=1 */) -> "RwBool":
    NTL_FUNCTION( "CNumberGui::Create" )

    NTL_ASSERT(byRemainCipher > 0, "CNumberGui::Create, invalid remain cipher : " << byRemainCipher)

    m_byHoriDirection = byHoriAlign
    m_byVertDirection = byVertAlign
    m_iNumGap = iNumGap
    m_byFlag = byFlag
    m_byRemainCipher = byRemainCipher
    m_i64Number = dMAX_NUMBER_ABS

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CNumberGui::Destroy" )

    UnsetAll()

    if m_EffectRate.pCallback:
        NTL_DELETE(m_EffectRate.pCallback)

    NTL_RETURNVOID()

def SetNumber(self, iNumber) -> "VOID":
    if m_i64Number == iNumber:
        return

    m_i64Number = iNumber

    # 자릿수를 알아보기 위해
    iNumber = abs(iNumber)

    if m_i64Number < dMAX_NUMBER_ABS:
        for i in range(0, dMAX_CHPHER):
            iCurNum = (iNumber - (iNumber/10*10))

            m_byCipher[i] = iCurNum

            iNumber = iNumber / 10

            # 몇자리 숫자인가
            if iNumber == 0:
                m_byCurCipher = i + 1
                break
    else:
        m_byCurCipher = 0


    CalcWidth()

def Update(self, fElapsed) -> "VOID":
    if m_EffectRate.bEnable:
        m_EffectRate.fElapsed += fElapsed

        if m_EffectRate.fElapsed >= m_EffectRate.fRemainTime:
            m_EffectRate.fElapsed = m_EffectRate.fRemainTime


        fRate = m_EffectRate.fStartRate + (m_EffectRate.fEndRate - m_EffectRate.fStartRate) * (m_EffectRate.fElapsed / m_EffectRate.fRemainTime)
        SetRate(fRate)


        if m_EffectRate.fElapsed == m_EffectRate.fRemainTime:
            m_EffectRate.bEnable = False
            if m_EffectRate.pCallback:
                m_EffectRate.pCallback.Call()

def SetPosition(self, iPosX, iPosY) -> "VOID":
    if m_iX_fromParent == iPosX and m_iY_fromParent == iPosY:
        return

    m_iX_fromParent = iPosX
    m_iY_fromParent = iPosY

    CalcWidth()

def SetRate(self, fRate) -> "VOID":
    if m_fRate == fRate:
        return

    m_fRate = fRate

    for i in range(0, NUM_NC):
        pSurface = m_srfNumber[i].GetSurface()

        pSurface.m_SnapShot.rtRect.SetRectWH(pSurface.m_Original.rtRect.left, pSurface.m_Original.rtRect.top, (pSurface.m_Original.rtRect.GetWidth() * fRate), (pSurface.m_Original.rtRect.GetHeight() * fRate))

    CalcWidth()

def EffectRate(self, fStartRate, fEndRate, fRemainTime) -> "VOID":
    if fStartRate == fEndRate:
        return

    if m_EffectRate.fStartRate < 0.:
        return

    if m_EffectRate.fEndRate < 0.:
        return

    m_EffectRate.bEnable = True
    m_EffectRate.fStartRate = fStartRate
    m_EffectRate.fEndRate = fEndRate
    m_EffectRate.fRemainTime = fRemainTime
    m_EffectRate.fElapsed = 0.

def GetRect(self) -> "CRectangle":
    rtRect: "CRectangle" = None

    # 좌우
    if m_byHoriDirection == ND_LEFT:
        rtRect.left = m_iX_fromParent - m_iWidth
        rtRect.right = m_iX_fromParent
    if m_byHoriDirection == ND_CENTER:
        rtRect.left = m_iX_fromParent - m_iWidth/2
        rtRect.right = m_iX_fromParent + m_iWidth/2
    elif m_byHoriDirection == ND_RIGHT:
        rtRect.left = m_iX_fromParent
        rtRect.right = m_iX_fromParent + m_iWidth

    # 상하
    if m_byVertDirection == NVD_CENTER:
        rtRect.top = m_iY_fromParent - m_iHeight/2
        rtRect.bottom = m_iY_fromParent + m_iHeight/2
    else:
        rtRect.top = m_iY_fromParent
        rtRect.bottom = m_iY_fromParent + m_iHeight

    return rtRect

def GetScreenRect(self) -> "CRectangle":
    rtScreen: "CRectangle" = None

    rtScreen = GetRect()

    rtScreen.left += m_ParentPos.x
    rtScreen.top += m_ParentPos.y
    rtScreen.right += m_ParentPos.x
    rtScreen.bottom += m_ParentPos.y

    return rtScreen

def CalcWidth(self) -> "VOID":
    m_iWidth = 0
    m_iHeight = 0

    if m_i64Number == dMAX_NUMBER_ABS:
        return

    m_iHeight = m_srfNumber[NC_0].GetHeight()

    for i in range(0, m_byCurCipher):
        m_iWidth += m_srfNumber[NC_0].GetWidth()
        m_iWidth += m_iNumGap

    # 유지되야할 최소 자릿수보다 실제 자릿수가 작다면
    if m_byCurCipher < m_byRemainCipher:
        byExpendCipher = m_byRemainCipher - m_byCurCipher

        for i in range(0, byExpendCipher):
            m_iWidth += m_srfNumber[NC_0].GetWidth()
            m_iWidth += m_iNumGap


    if m_i64Number > 0 and m_byFlag & dNCFLAG_PLUS:
        m_iWidth += m_srfNumber[ NC_PLUS ].GetWidth()
    elif m_i64Number < 0 and m_byFlag & dNCFLAG_MINUS:
        m_iWidth += m_srfNumber[ NC_MINUS ].GetWidth()
    else:
        m_iWidth -= m_iNumGap

def Render(self, bRenderTop=False */) -> "VOID":
    if IsShow() == False:
        return

    if m_i64Number == dMAX_NUMBER_ABS:
        return


    iPosX = m_ParentPos.x + m_iX_fromParent
    iPosY = m_ParentPos.y + m_iY_fromParent

    # 수평 위치
    if m_byHoriDirection == ND_LEFT:
        iPosX -= m_iWidth
    elif m_byHoriDirection == ND_CENTER:
        iPosX -= m_iWidth/2

    # 상하 위치
    if m_byVertDirection == NVD_CENTER:
        iPosY -= m_iHeight/2
    elif m_byVertDirection == NVD_BOTTOM:
        iPosY -= m_iHeight


    if m_i64Number > 0 and m_byFlag & dNCFLAG_PLUS:
        m_srfNumber[ NC_PLUS ].SetPosition(iPosX, iPosY)
        m_srfNumber[ NC_PLUS ].Render()

        iPosX += m_srfNumber[ NC_PLUS ].GetWidth()
        iPosX += m_iNumGap
    elif m_i64Number < 0 and m_byFlag & dNCFLAG_MINUS:
        m_srfNumber[ NC_MINUS ].SetPosition(iPosX, iPosY)
        m_srfNumber[ NC_MINUS ].Render()

        iPosX += m_srfNumber[ NC_MINUS ].GetWidth()
        iPosX += m_iNumGap

    # 유지되야할 최소 자릿수보다 실제 자릿수가 작다면 0으로 먼저 채운다
    if m_byCurCipher < m_byRemainCipher:
        byExpendCipher = m_byRemainCipher - m_byCurCipher

        for i in range(0, byExpendCipher):
            m_srfNumber[NC_0].SetPosition(iPosX, iPosY)
            m_srfNumber[NC_0].Render()

            iPosX += m_srfNumber[NC_0].GetWidth()
            iPosX += m_iNumGap

    for i in range(1, m_byCurCipher + 1):
        if m_byCurCipher < dMAX_CHPHER:
            m_srfNumber[ m_byCipher[m_byCurCipher - i] ].SetPosition(iPosX, iPosY)
            m_srfNumber[ m_byCipher[m_byCurCipher - i] ].Render(bRenderTop)

        iPosX += m_srfNumber[NC_0].GetWidth()
        iPosX += m_iNumGap
