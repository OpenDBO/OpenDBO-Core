# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGui.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGui.cpp` (409 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

def __init__(self):
    m_strName = "BLANK"
    m_pThis = 0
    m_hCompPage = 0
    m_bSerialize = False

def __init__(self, pName):
    m_strName = pName
    m_pThis = 0
    m_hCompPage = 0
    m_bSerialize = False

def __del__(self):
    UnLinkAll()
    # a GUI deleted without RemoveGui left a dangling entry in the manager's map
    GetNtlGuiManager().RemoveGuiByPointer( self )
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

def AddResPage(self, str) -> None:
    pResMgr = CNtlPLGuiManager.GetInstance().GetReourceManager()
    pResMgr.AddPage(str)
    m_strResPage = str

def AddSurPage(self, str) -> None:
    pSurMgr = CNtlPLGuiManager.GetInstance().GetSurfaceManager()
    pSurMgr.AddPage(str)
    m_strSurPage = str

def AddCompPage(self, str) -> None:
    pCompMgr = CNtlPLGuiManager.GetInstance().GetComponentManager()
    m_hCompPage = pCompMgr.AddPage(str)
    m_strCompPage = str

def RemoveResPage(self, str) -> None:
    pResMgr = CNtlPLGuiManager.GetInstance().GetReourceManager()
    pResMgr.RemovePage(str)
    m_strResPage = ""

def RemoveSurPage(self, str) -> None:
    pSurMgr = CNtlPLGuiManager.GetInstance().GetSurfaceManager()
    pSurMgr.RemovePage(str)
    m_strSurPage = ""

def RemoveCompPage(self, str) -> None:
    pCompMgr = CNtlPLGuiManager.GetInstance().GetComponentManager()
    pCompMgr.RemovePage(m_hCompPage)

def Create(self, strResPage, strSurPage, strCompPage) -> "RwBool":
    if not strResPage.empty():
        AddResPage( strResPage )
    if not strSurPage.empty():
        AddSurPage( strSurPage )
    if not strCompPage.empty():
        AddCompPage( strCompPage )

    return True

def Destroy(self) -> None:
    if not m_strSurPage.empty():
        RemoveSurPage(m_strSurPage)
    if not m_strResPage.empty():
        RemoveResPage(m_strResPage)
    if not m_strCompPage.empty():
        RemoveCompPage(m_strCompPage)

    # a gui that missed (or unbalanced) its RemoveUpdateFunc would be updated after it is deleted
    CNtlPLGuiManager.GetInstance().RemoveUpdateFuncWithoutRefCheck(self)
    CNtlPLGuiManager.GetInstance().RemoveUpdateBeforeFuncWithoutRefCheck(self)

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def UpdateBeforeCamera(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def Render(self) -> None:
    pass  # TODO(snake): port the rest of this

def LoadUserOption(self, s) -> "RwBool":
    chSerializeType: "RwChar" = None
    rtPos: "CRectangle" = None

    while 1:
        s >> chSerializeType
        match chSerializeType:
            case PLGUI_SERIALIZE_POS_X:
                s >> rtPos.left
            break
            case PLGUI_SERIALIZE_POS_Y:
                s >> rtPos.top
            if m_pThis:
                m_pThis.SetPosition(rtPos.left, rtPos.top)
            break
            case PLGUI_SERIALIZE_END:
                return True
            break
            case _:
                return False
            break

    return True

def SaveUserOption(self, s) -> "RwBool":
    if m_pThis == None:
        s << PLGUI_SERIALIZE_END
        return True

    rt = m_pThis.GetPosition()

    s << PLGUI_SERIALIZE_POS_X
    s << rt.left
    s << PLGUI_SERIALIZE_POS_Y
    s << rt.top

    s << PLGUI_SERIALIZE_END

    return True

def SetName(self, pName) -> None:
    m_strName = pName

def CreateComponents(self, pParent) -> None:
    pSurMgr = CNtlPLGuiManager.GetInstance().GetSurfaceManager()
    pCompMgr = CNtlPLGuiManager.GetInstance().GetComponentManager()
    pCompMgr.CreateComponents (m_hCompPage, pParent, pSurMgr)

def DestroyComponents(self) -> None:
    pCompMgr = CNtlPLGuiManager.GetInstance().GetComponentManager()
    pCompMgr.DestroyComponents (m_hCompPage)

    m_pThis = None

def GetComponent(self, str) -> "gui.CComponent":
    pCompMgr = CNtlPLGuiManager.GetInstance().GetComponentManager()
    return pCompMgr.GetComponent(m_hCompPage,str)

def Resize(self, iWidth, iHeight) -> None:
    rect = m_pThis.GetClientRect()
    rect.right = rect.left + rect.GetWidth()
    rect.bottom = rect.top + rect.GetHeight()

    #m_pThis->Resize(rect);
    m_pThis.SetPosition( rect )

def RaiseTop(self) -> None:
    if m_pThis:
        m_pThis.Raise()

def Lower(self) -> None:
    if m_pThis:
        m_pThis.Lower()

def Popup(self, bPopup) -> None:
    if m_pThis:
        m_pThis.Popup(bPopup)

def Show(self, bShow) -> None:
    if m_pThis:
        m_pThis.Show (bShow)

def IsShow(self) -> "RwBool":
    if not m_pThis:
        return False

    if m_pThis.IsVisible():
        return True

    return False

def Enable(self, bEnable) -> None:
    if m_pThis:
        m_pThis.Enable (bEnable)

def IsEnable(self) -> "RwBool":
    if not m_pThis:
        return False

    return m_pThis.IsEnabled ()

def SetMovable(self, bMovable) -> None:
    m_pThis.SetMovable(bMovable)

def SetPosition(self, nX, nY) -> None:
    if m_pThis:
        #CRectangle OldPosition = m_pThis->GetPosition();

        m_pThis.SetPosition(nX,nY)

def SetPosition(self, rect) -> None:
    #CRectangle OldPosition = m_pThis->GetPosition();

    m_pThis.SetPosition(rect)

def GetPosition(self) -> "CRectangle":
    CRectangle rect(0, 0, 0, 0)
    if m_pThis:
        rect = m_pThis.GetPosition()

    return rect

def GetWidth(self) -> "RwInt32":
    return m_pThis.GetWidth()

def GetHeight(self) -> "RwInt32":
    return m_pThis.GetHeight()

def SetAlpha(self, byAlpha) -> None:
    if m_pThis:
        m_pThis.SetAlpha( byAlpha )

def CenterAlign(self, uiWidth, uiHeight) -> None:
    rect = GetPosition()
    iPosX = ( uiWidth - rect.GetWidth() ) / 2
    iPosY = ( uiHeight - rect.GetHeight() ) / 2

    SetPosition( iPosX, iPosY )

def Link(self, pDialog) -> None:
    it = m_listLinked.begin()
    while True:  # was: for(; it != m_listLinked.end() ; ++it)  TODO(snake): figure out what this loop does
        if *it == pDialog:
            return

    m_listLinked.push_back(pDialog)

def UnLink(self, pDialog) -> None:
    it = m_listLinked.begin()
    while True:  # was: for(; it != m_listLinked.end() ; ++it)  TODO(snake): figure out what this loop does
        if *it == pDialog:
            m_listLinked.erase(it)
            return

def UnLinkAll(self) -> None:
    m_listLinked.clear()

def RaiseLinked(self) -> None:
    m_pThis.Raise()

    it = m_listLinked.begin()
    while True:  # was: for(; it != m_listLinked.end() ; ++it)  TODO(snake): figure out what this loop does
        (*it).Raise()

def ShowLinked(self, bShow) -> None:
    it = m_listLinked.begin()
    while True:  # was: for(; it != m_listLinked.end() ; ++it)  TODO(snake): figure out what this loop does
        (*it).Show(bShow)

def MoveLinkedPLGui(self, nAdjustX, nAdjustY) -> None:
    it = m_listLinked.begin()
    while True:  # was: for(; it != m_listLinked.end() ; ++it)  TODO(snake): figure out what this loop does
        rect = (*it).GetPosition()

        rect.left += nAdjustX
        rect.top += nAdjustY
        rect.right += nAdjustX
        rect.bottom += nAdjustY

        (*it).SetPosition(rect)
        (*it).Raise()

def IsHaveLinkedGui(self) -> "RwBool":
    if m_listLinked.size() > 0:
        return True

    return False

def EnableSerialize(self, bSerialize) -> None:
    m_bSerialize = bSerialize

def IsEnableSerialize(self) -> "RwBool":
    return m_bSerialize

def GetLinkedArea(self) -> "CRectangle":
    rtArea = m_pThis.GetScreenRect()
    it = m_listLinked.begin()

    while True:  # was: for(; it != m_listLinked.end() ; ++it)  TODO(snake): figure out what this loop does
        rect = (*it).GetPosition()

        if rect.left < rtArea.left:
            rtArea.left = rect.left

        if rect.top < rtArea.top:
            rtArea.top = rect.top

        if rect.right > rtArea.right:
            rtArea.right = rect.right

        if rect.bottom > rtArea.bottom:
            rtArea.bottom = rect.bottom

    return rtArea
