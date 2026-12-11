# -*- coding: utf-8 -*-
"""
DboClient/Client/NetPySideView.py

Python module, lovingly hand-ported from `DboClient/Client/NetPySideView.cpp` (329 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from NetPySideView import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# sl
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)


from DboGlobal import *  # noqa: F403 (it is fine)

NOTIFY_SHOWTIME_MAX = 5.0 ///< Notify 정보를 보여줄 시간 (초)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)
    ZeroMemory(m_UpdateNetPyInfo, len(m_UpdateNetPyInfo))
    m_dwUpdateNetPyPoint = 0
    m_fRemainTime = m_UpdateNetPyInfo.timeNextGainTime = NETPY_POINTS_TIME_REWARD * 60
    m_UpdateNetPyInfo.dwAccumlationNetPy = 0
    #m_type = E_NETPY_INFO;
    m_type = E_NETPY_NOTIFY
    m_fNotifyShowTime = 0.0
    m_bIsPCBang = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("", "gui\\NetPySideView.srf", "gui\\NetPySideView.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 배경
    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("NetPySideView.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("NetPySideView.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("NetPySideView.srf", "srfDialogBackDown"))

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect( self, CNetPySideViewGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect(self, CNetPySideViewGui.OnMove)
    m_slotResize = m_pThis.SigMove().Connect(self, CNetPySideViewGui.OnResize)

    #////////////////////////////////////////////////////////////////////////
    # 현재 NetPy 정보
    rect: "CRectangle" = None
    rect.SetRectWH(20, 10, 250, 14)
    # 다음 NetPy 획득까지 남은 시간
    m_pstbRemainTimeTitle = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pstbRemainTimeTitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbRemainTimeTitle.SetTextColor(INFOCOLOR_13)
    m_pstbRemainTimeTitle.SetText(GetDisplayStringManager().GetString("DST_NETPY_REMAIN_TIME"))


    rect.SetRectWH(20, 26, 250, 14)
    m_pstbRemainTimeData = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pstbRemainTimeData.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbRemainTimeData.SetTextColor(RGB(255, 255, 255))


    # 누적 획득 넷피
    rect.SetRectWH(20, 50, 250, 14)
    m_pstbGetTitle = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pstbGetTitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbGetTitle.SetTextColor(INFOCOLOR_13)
    m_pstbGetTitle.SetText(GetDisplayStringManager().GetString("DST_NETPY_GET_NETPY"))


    rect.SetRectWH(20, 66, 250, 14)
    m_pstbGetData = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pstbGetData.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbGetData.SetTextColor(RGB(255, 255, 255))


    # 현재 넷피
    rect.SetRectWH(20, 90, 250, 14)
    m_pstbCurrentTitle = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pstbCurrentTitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbCurrentTitle.SetTextColor(INFOCOLOR_13)
    m_pstbCurrentTitle.SetText(GetDisplayStringManager().GetString("DST_NETPY_CURRENT_NETPY"))


    rect.SetRectWH(20, 106, 250, 14)
    m_pstbCurrentData = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pstbCurrentData.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbCurrentData.SetTextColor(RGB(255, 255, 255))

    #////////////////////////////////////////////////////////////////////////
    # NetpY 획득 정보

    rect.SetRectWH(20, 10, 250, 14)
    m_pstbGetPoint = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pstbGetPoint.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbGetPoint.SetTextColor(INFOCOLOR_13)

    LinkMsg(g_EventUpdateNetPy)
    LinkMsg(g_EventNetMarbleMemberShipNfy)

    GetNtlGuiManager().AddUpdateFunc(self)

    Show(False)

    return True

def Destroy(self) -> "VOID":
    GetNtlGuiManager().RemoveUpdateFunc(self)

    UnLinkMsg(g_EventUpdateNetPy)
    UnLinkMsg(g_EventNetMarbleMemberShipNfy)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()
def OnPressESC(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnSideViewOpen(self, pData) -> "VOID":
    type = pData
    SetState(type)

    Show(True)

def OnSideViewClose(self) -> "VOID":
    Show(False)

def OnSideViewLocate(self, rectSideIcon) -> "VOID":
    iHeight = m_bIsPCBang? NETPY_SIDEVIEW_HEIGHT_PCBANG : NETPY_SIDEVIEW_HEIGHT_NORMAL
    m_pThis.SetHeight(iHeight)
    LocateComponent()
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - iHeight)

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventUpdateNetPy:
        LastAcumulation = m_UpdateNetPyInfo.dwAccumlationNetPy
        pData = msg.pData
        memcpy_s(m_UpdateNetPyInfo, len(SDboEventUpdateNetPy), pData, len(SDboEventUpdateNetPy))
        m_fRemainTime = m_UpdateNetPyInfo.timeNextGainTime

        m_UpdateNetPyInfo.dwAccumlationNetPy += LastAcumulation
        if LastAcumulation < m_UpdateNetPyInfo.dwAccumlationNetPy:
            m_dwUpdateNetPyPoint = pData.netPy - Logic_GetNetPy()
            SetState(E_NETPY_NOTIFY)
            m_bIsPCBang = False
            Show(True)
        else:
            m_UpdateNetPyInfo.timeNextGainTime = m_fRemainTime
    elif msg.Id == g_EventNetMarbleMemberShipNfy:
        SetState(E_NETPY_INFO)
        m_bIsPCBang = True

def LocateComponent(self) -> "VOID":
    m_BackPanel.SetRect( m_pThis.GetScreenRect() )

def OnMove(self, iOldX, iOldY) -> "VOID":
    LocateComponent()

def OnResize(self, iOldW, iOldH) -> "VOID":
    LocateComponent()

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()

def SetState(self, type) -> "VOID":
    m_pstbRemainTimeTitle.Show(False)
    m_pstbRemainTimeData.Show(False)
    m_pstbGetTitle.Show(False)
    m_pstbGetData.Show(False)
    m_pstbCurrentTitle.Show(False)
    m_pstbCurrentData.Show(False)
    m_pstbGetPoint.Show(False)

    match type:
        case E_NETPY_INFO:
            OnShowInfo()
        break
        case E_NETPY_NOTIFY:
            OnShowNotify()
        break

    m_type = type

def OnShowInfo(self) -> "VOID":
    m_pstbCurrentTitle.Show(True)
    m_pstbCurrentData.Show(True)

    if m_bIsPCBang:
        m_pstbRemainTimeTitle.Show(True)
        m_pstbRemainTimeData.Show(True)
        m_pstbGetTitle.Show(True)
        m_pstbGetData.Show(True)

        m_pThis.SetHeight(NETPY_SIDEVIEW_HEIGHT_PCBANG)

        # 남은 시간
        wcRemainTime = [0,]
        if m_UpdateNetPyInfo.timeNextGainTime > 60:  # 분단위
            swprintf_s(wcRemainTime, L"%d %s", m_UpdateNetPyInfo.timeNextGainTime / 60, GetDisplayStringManager().GetString("DST_TIME_MINUTE"))
        else:  # 초 단위
            swprintf_s(wcRemainTime, L"%d %s", m_UpdateNetPyInfo.timeNextGainTime, GetDisplayStringManager().GetString("DST_TIME_SECOND"))
        m_pstbRemainTimeData.SetText(wcRemainTime)

        # 획득 넷피
        wcAccumNetPy = [0,]
        swprintf_s(wcAccumNetPy, L"%d %s", m_UpdateNetPyInfo.dwAccumlationNetPy, GetDisplayStringManager().GetString("DST_NETPY_POINT"))
        m_pstbGetData.SetText(wcAccumNetPy)

        m_pstbCurrentTitle.SetPosition(20, 90)
        m_pstbCurrentData.SetPosition(20, 106)
    else:
        m_pThis.SetHeight(NETPY_SIDEVIEW_HEIGHT_NORMAL)
        m_pstbCurrentTitle.SetPosition(20, 10)
        m_pstbCurrentData.SetPosition(20, 26)

    LocateComponent()

    # 총 넷피
    wcTotalNetPy = [0,]
    swprintf_s(wcTotalNetPy, L"%d %s", Logic_GetNetPy(), GetDisplayStringManager().GetString("DST_NETPY_POINT"))
    m_pstbCurrentData.SetText(wcTotalNetPy)

def OnShowNotify(self) -> "VOID":
    m_pstbGetPoint.Show(True)

    m_pThis.SetHeight(NETPY_SIDEVIEW_HEIGHT_NFY)

    LocateComponent()

    # 메시지
    wcNotify = [0,]
    swprintf_s(wcNotify, GetDisplayStringManager().GetString("DST_NETPY_GET_NOTIFY"), m_dwUpdateNetPyPoint)
    m_pstbGetPoint.SetText(wcNotify)

def Update(self, fElapsed) -> "VOID":
    # 남은 시간 계산
    if m_UpdateNetPyInfo.timeNextGainTime > 0 and m_fRemainTime > 0.0:
        # the texts only change when the whole second does: rebuilding them every frame went
        # through gdi for each character of three text boxes
        dwShownTime = m_UpdateNetPyInfo.timeNextGainTime

        m_fRemainTime -= fElapsed
        m_fRemainTime = max(0.0, m_fRemainTime)

        m_UpdateNetPyInfo.timeNextGainTime = m_fRemainTime

        if m_UpdateNetPyInfo.timeNextGainTime == 0.0:
            GetDboGlobal().GetGamePacketGenerator().SendNetPyAddPointsByTime()
            m_UpdateNetPyInfo.timeNextGainTime = m_fRemainTime = NETPY_POINTS_TIME_REWARD * 60


        if m_UpdateNetPyInfo.timeNextGainTime != dwShownTime and m_pstbCurrentData.IsVisible():  # Info 정보 표시중이면 갱신한다.
            OnShowInfo()

    if m_pstbGetPoint.IsVisible():
        m_fNotifyShowTime += fElapsed

        if m_fNotifyShowTime > NOTIFY_SHOWTIME_MAX:
            Show(False)
            m_fNotifyShowTime = 0.0
