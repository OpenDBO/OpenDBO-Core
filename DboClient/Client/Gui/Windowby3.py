# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/Windowby3.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/Windowby3.cpp` (231 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

def SetType(self, byWinType) -> "VOID":
    m_byWinType = byWinType

def SetRect(self, rect) -> "VOID":
    SetRectWH(rect.left, rect.top, rect.GetWidth(), rect.GetHeight())

def SetRectWH(self, iPosX, iPosY, iWidth, iHeight) -> "VOID":
    if m_byWinType == WT_VERTICAL:
        m_Window[0].SetRectWH(iPosX, iPosY, m_Window[0].GetWidth(), iHeight)
        m_Window[1].SetRectWH(iPosX + m_Window[0].GetWidth(), iPosY, iWidth - m_Window[0].GetWidth() - m_Window[2].GetWidth(), iHeight)
        m_Window[2].SetRectWH(iPosX + m_Window[0].GetWidth() + m_Window[1].GetWidth(), iPosY, m_Window[2].GetWidth(), iHeight)
    else:
        m_Window[0].SetRectWH(iPosX, iPosY, iWidth, m_Window[0].GetHeight())
        m_Window[1].SetRectWH(iPosX, iPosY + m_Window[0].GetHeight(), iWidth, iHeight - m_Window[0].GetHeight() - m_Window[2].GetHeight())
        m_Window[2].SetRectWH(iPosX, iPosY + m_Window[0].GetHeight() + m_Window[1].GetHeight(), iWidth, m_Window[2].GetHeight())

def SetSize(self, uiWidth, uiHeight) -> "VOID":
    m_bSetSize = True

    # 윈도우 위치 조정
    rect = [None] * WINDOWS_NUM  # was CRectangle[WINDOWS_NUM]
    m_Window[0].GetRect(rect[0])
    m_Window[1].GetRect(rect[1])
    m_Window[2].GetRect(rect[2])

    if m_byWinType == WT_VERTICAL:
        uiCenterWidth = uiWidth - m_Window[0].GetWidth() - m_Window[2].GetWidth()

        m_Window[0].SetSize(rect[0].GetWidth(), uiHeight)
        m_Window[0].GetRect(rect[0])

        m_Window[1].SetRectWH(rect[0].right, rect[0].top, uiCenterWidth, uiHeight)
        m_Window[1].GetRect(rect[1])

        m_Window[2].SetRectWH(rect[1].right, rect[1].top, rect[2].GetWidth(), uiHeight)
    else:
        uiCenterHeight = uiHeight- m_Window[0].GetHeight() - m_Window[2].GetHeight()

        m_Window[0].SetSize(uiWidth, m_Window[0].GetHeight())
        m_Window[0].GetRect(rect[0])

        m_Window[1].SetRectWH(rect[0].left, rect[0].bottom, uiWidth, uiCenterHeight)
        m_Window[1].GetRect(rect[1])

        m_Window[2].SetRectWH(rect[1].left, rect[1].bottom, uiWidth, rect[2].GetHeight() )

def SetAlpha(self, byAlpha) -> "VOID":
    for i in range(0, WINDOWS_NUM):
        m_Window[i].SetAlpha(byAlpha)

def SetSurface(self, byIndex, surface) -> "VOID":
    m_Window[byIndex].SetSurface(surface)

def SetPosition(self, iPosX, iPosY) -> "VOID":
    iAdjustX = 0

    for i in range(0, WINDOWS_NUM):
        if m_byWinType == WT_VERTICAL:
            m_Window[i].SetPosition(iPosX + iAdjustX, iPosY)
            iAdjustX += m_Window[i].GetWidth()
        else:
            m_Window[i].SetPosition(iPosX, iPosY + iAdjustX)
            iAdjustX += m_Window[i].GetHeight()

def SetPositionfromParent(self, iPosX, iPosY) -> "VOID":
    NTL_ASSERT(m_bSetSize, "CWindowby3::SetPositionfromParent, Not excute CWindowby3::SetSize")

    rect: "CRectangle" = None
    iAdjust = 0

    for i in range(0, WINDOWS_NUM):
        m_Window[i].GetRect(rect)

        if m_byWinType == WT_VERTICAL:
            m_Window[i].SetPositionfromParent(iPosX + iAdjust, iPosY)
            iAdjust += m_Window[i].GetWidth()
        else:
            m_Window[i].SetPositionfromParent(iPosX, iPosY + iAdjust)
            iAdjust += m_Window[i].GetHeight()

def SetPositionbyParent(self, iParentPosX, iParentPosY) -> "VOID":
    for i in range(0, WINDOWS_NUM):
        m_Window[i].SetPositionbyParent(iParentPosX, iParentPosY)

def GetPositionX(self) -> "RwInt32":
    rect: "CRectangle" = None
    m_Window[0].GetRect(rect)

    return rect.left

def GetPositionY(self) -> "RwInt32":
    rect: "CRectangle" = None
    m_Window[0].GetRect(rect)

    return rect.top

def GetWidth(self) -> "RwInt32":
    if m_byWinType == WT_VERTICAL:
        return m_Window[0].GetWidth() + m_Window[1].GetWidth() + m_Window[2].GetWidth()
    else:
        return m_Window[0].GetWidth()

def GetHeight(self) -> "RwInt32":
    if m_byWinType == WT_VERTICAL:
        return m_Window[0].GetHeight()
    else:
        return m_Window[0].GetHeight() + m_Window[1].GetHeight() + m_Window[2].GetHeight()

def GetPosfromParent(self) -> "CPos":
    return m_Window[0].GetPosfromParent()

def Show(self, bShow) -> "VOID":
    for i in range(0, WINDOWS_NUM):
        m_Window[i].Show(bShow)

def Render(self, bTopRender=False */) -> "VOID":
    for i in range(0, WINDOWS_NUM):
        m_Window[i].Render(bTopRender)

def SetClippingRect(self, parentRtClipping) -> "VOID":
    for i in range(0, WINDOWS_NUM):
        if parentRtClipping:
            m_rtClipping: "CRectangle" = None
            rtParentScreen = parentRtClipping

            rtSelfScreen: "CRectangle" = None
            m_Window[i].GetRect(rtSelfScreen)

            if rtParentScreen.left > rtSelfScreen.left:
                m_rtClipping.left = rtParentScreen.left
            else:
                m_rtClipping.left = rtSelfScreen.left

            if rtParentScreen.top > rtSelfScreen.top:
                m_rtClipping.top = rtParentScreen.top
            else:
                m_rtClipping.top = rtSelfScreen.top

            if rtParentScreen.right < rtSelfScreen.right:
                m_rtClipping.right = rtParentScreen.right
            else:
                m_rtClipping.right = rtSelfScreen.right

            if rtParentScreen.bottom < rtSelfScreen.bottom:
                m_rtClipping.bottom = rtParentScreen.bottom
            else:
                m_rtClipping.bottom = rtSelfScreen.bottom

            m_Window[i].SetClippingRect(m_rtClipping)
            m_Window[i].SetClippingMode(True)
        else:
            m_Window[i].SetClippingMode(False)

def PtInRect(self, iPosX, iPosY) -> "RwBool":
    CRectangle rect_0, rect_2

    m_Window[0].GetRect(rect_0)
    m_Window[2].GetRect(rect_2)

    if rect_0.left <= iPosX and iPosX <= rect_2.right and rect_0.top <= iPosY and iPosY <= rect_2.bottom:
        return True

    return False
