# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DBCSideIconGui.cpp` (370 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBCSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSlApi import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)

# Sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBC import *  # noqa: F403 (it is fine)
from DBOLogic import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# CDBCSideIconGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)
    ,m_eIconImageType(E_ICON_NO_SEASON)
    m_bDBCComplete = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CDBCSideIconGui::Create" )

    if not CNtlPLGui.Create("", "gui\\DBCSideIcon.srf", "gui\\DBCSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 비시즌 아이콘 버튼
    m_pBtnNoSeason = (gui.CButton*)GetComponent("btnDBCSideIconNoSeason")
    m_slotNoSeasonButton = m_pBtnNoSeason.SigClicked().Connect(self, CDBCSideIconGui.OnIconButtonClicked)

    # 시즌 아이콘 버튼
    m_pBtnSeason = (gui.CButton*)GetComponent("btnDBCSideIconSeason")
    m_slotSeasonButton = m_pBtnSeason.SigClicked().Connect(self, CDBCSideIconGui.OnIconButtonClicked)

    # 수집 완료 아이콘 버튼
    m_pBtnCollect = (gui.CButton*)GetComponent("btnDBCSideIconCollect")
    m_slotCollectButton = m_pBtnCollect.SigClicked().Connect(self, CDBCSideIconGui.OnIconButtonClicked)

    LinkMsg(g_EventDBCShedule_Info)
    LinkMsg(g_EventSobCheckItemInOut)

    ResetSheduleInfo()

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDBCSideIconGui::Destroy")

    UnLinkMsg(g_EventDBCShedule_Info)
    UnLinkMsg(g_EventSobCheckItemInOut)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnSideViewClosed(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnIconButtonClicked(self, pComponent) -> None:
    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_DBC, (VOID*)&m_eIconImageType)

def SetIconImageType(self, eType) -> "VOID":
    m_eIconImageType = eType

    m_pBtnNoSeason.Show(False)
    m_pBtnSeason.Show(False)
    m_pBtnCollect.Show(False)

    match eType:
        case E_ICON_NO_SEASON:
            m_pBtnNoSeason.Show(True)
            break
        case E_ICON_SEASON:
            m_pBtnSeason.Show(True)
            break
        case E_ICON_COLLECT:
            m_pBtnCollect.Show(True)
            break
        case _:
            NTL_ASSERTFAIL("CDBCSideIconGui::SetIconImageType, Wrong type : " << eType)

def GetIconImageType(self) -> "eDBCSideIconType":
    return m_eIconImageType

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDBCSideIconGui::HandleEvents")

    if msg.Id == g_EventDBCShedule_Info or msg.Id == g_EventSobCheckItemInOut:  # 서버로부터 정보를 받거나 인벤토리의 아이템이 변경되었을때
        if IsCollectComplete():  # 드래곤볼을 다 모았는지 체크한다.
            if GetIconImageType() != E_ICON_COLLECT:
                Logic_PlayGUISound(GSD_SYSTEM_WINDOW_ALREAT)
                SetIconImageType(E_ICON_COLLECT)

            NTL_RETURNVOID()
        else:
            ResetSheduleInfo()

    NTL_RETURNVOID()

def IsCollectComplete(self) -> "RwBool":
    # 인벤토리에서 드래곤볼을 검사한다.
    for type in range(DRAGON_BALL_TYPE_BASIC, DRAGON_BALL_TYPE_COUNT):
        pData = API_GetTableContainer().GetDragonBallTable().GetDBTbldat(type)
        if not pData:
            continue

        m_bDBCComplete = True

        for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
            if Logic_FindInventoryItemByTableId(pData.aBallTblidx[i]) == None:
                m_bDBCComplete = False
                break

        if m_bDBCComplete:
            return m_bDBCComplete

    return m_bDBCComplete

def ResetSheduleInfo(self) -> "VOID":
    # Kell's comment : 드래곤볼 수집 기간이 아닌 경우에는 출력하지 않음으로 변경( 08. 07. 03 )
    if GetDboGlobal().GetDBCScheduleInfo().bIsAlive:  # 기간중인지 유무
        SetIconImageType(E_ICON_SEASON)

        if IsShow() == False:
            Logic_PlayGUISound(GSD_SYSTEM_WINDOW_ALREAT)
            Show( True )
    else:
        # SetIconImageType(E_ICON_NO_SEASON);
        Show( False )



#////////////////////////////////////////////////////////////////////////
# CDBCSideViewGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CDBCSideViewGui::Create" )

    if not CNtlPLGui.Create("", "gui\\DBCSideView.srf", "gui\\DBCSideView.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    rect: "CRectangle" = None

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 닫기 버튼
    m_pExitButton = (gui.CButton*)GetComponent("btnClose")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CDBCSideViewGui.OnExitClicked)

    # 배경
    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("DBCSideView.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("DBCSideView.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("DBCSideView.srf", "srfDialogBackDown"))

    # Side View 제목
    rect.SetRectWH(20, 20, 250, 14)
    m_pTitle = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pTitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTitle.Enable(False)

    # 알림 메세지
    rect.SetRectWH(20, 50, 250, 14)
    m_pNotify = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pNotify.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pNotify.SetTextColor( RGB(255, 255, 255) )
    m_pNotify.Enable(False)

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect( self, CDBCSideViewGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect(self, CDBCSideViewGui.OnMove)
    m_slotResize = m_pThis.SigMove().Connect(self, CDBCSideViewGui.OnResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDBCSideViewGui::Destroy")


    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnPressESC(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnSideViewOpen(self, pData) -> None:
    pType = pData
    SetState(*pType)

    Show(True)

def OnSideViewClose(self) -> None:
    Show(False)

def OnSideViewLocate(self, rectSideIcon) -> None:
    iHeight = 100
    m_pThis.SetHeight(iHeight)
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - iHeight)

def SetState(self, eState) -> "VOID":
    wstrTitle: "str" = None
    wstrTerm: "str" = None

    match eState:
        case E_ICON_NO_SEASON:
            wstrTitle = GetDisplayStringManager().GetString("DST_DBC_NO_SEASON")
        m_pTitle.SetTextColor(RGB(152, 255, 210))
        m_pTitle.SetText(wstrTitle.c_str())
        m_pNotify.Clear()
        break
        case E_ICON_SEASON:
            wstrTitle = GetDisplayStringManager().GetString("DST_DBC_SEASON")
            m_pTitle.SetTextColor(RGB(43, 255, 243))
            m_pTitle.SetText(wstrTitle.c_str())

            # 기간 : -월 -일 ~ -월 -일
            buf = [0,]
            tm tmStart, tmEnd
            localtime_s(tmStart, GetDboGlobal().GetDBCScheduleInfo().nStartTime)
            localtime_s(tmEnd, GetDboGlobal().GetDBCScheduleInfo().nEndTime)
            swprintf_s(buf, L"%s : %d%s %d%s ~ %d%s %d%s", GetDisplayStringManager().GetString("DST_TERM"), tmStart.tm_mon + 1, GetDisplayStringManager().GetString("DST_TIME_MONTH"), tmStart.tm_mday, GetDisplayStringManager().GetString("DST_TIME_DAY"), tmEnd.tm_mon + 1, GetDisplayStringManager().GetString("DST_TIME_MONTH"), tmEnd.tm_mday, GetDisplayStringManager().GetString("DST_TIME_DAY"))
            m_pNotify.SetText(buf)

        break
        case E_ICON_COLLECT:
            wstrTitle = GetDisplayStringManager().GetString("DST_DBC_COLLECT_COMPLETE")
        wstrTerm = GetDisplayStringManager().GetString("DST_DBC_REWARD_COMMENT")
        m_pTitle.SetTextColor(RGB(198, 255, 0))
        m_pTitle.SetText(wstrTitle.c_str())
        m_pNotify.SetText(wstrTerm.c_str())
        break
        case _:
            NTL_ASSERTFAIL("CDBCSideViewGui::SetState, Wrong index : " << eState)
        break

def LocateComponent(self) -> "VOID":
    rect: "CRectangle" = None
    rtScreen = m_pThis.GetScreenRect()

    m_BackPanel.SetRect( rtScreen )

def OnExitClicked(self, pComponent) -> "VOID":
    Show(False)


def OnMove(self, iOldX, iOldY) -> "VOID":
    LocateComponent()

def OnResize(self, iOldW, iOldH) -> "VOID":
    LocateComponent()

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDBCSideViewGui::HandleEvents")


    NTL_RETURNVOID()
