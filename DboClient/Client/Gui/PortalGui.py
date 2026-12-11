# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PortalGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PortalGui.cpp` (713 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PortalGui import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# PL
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)


# Simul
from NtlSLApi import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from PortalTable import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSlGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)


# DBO
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventHandler import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pcbbSearchWorld = None
    m_ppnlStartPoint = None
    m_ppnlTownPoint = None
    m_ppnlCampPoint = None
def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> "VOID":
    m_nCurrIdx = 0
    m_nSelectIdx = 0
    m_hNPCSerialID = INVALID_SERIAL_ID
    m_bTeleportSuccess = False
    m_hNPCPortalAddSerialID = INVALID_SERIAL_ID

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("gui\\Portal.rsr","gui\\Portal.srf", "gui\\Portal.frm"):
        NTL_RETURN(False)

    Init()

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pBtnExit = (gui.CButton*)GetComponent("btnExit")

    m_srfPortalMap[E_PORTAL_SEARCH_WORLD] = GetNtlGuiManager().GetSurfaceManager().GetSurface("Portal.srf", "srfPortalMap")
    m_srfPortalMap[E_PORTAL_SEARCH_FEARLAND] = GetNtlGuiManager().GetSurfaceManager().GetSurface("Portal.srf", "srfFearLandPortalMap")

    m_pSttStartPoint = (gui.CStaticBox*)GetComponent("sttStartPoint")
    m_pSttStartPoint.SetText(GetDisplayStringManager().GetString("DST_PORTAL_ICON_START"))

    m_pSttEnablePoint = (gui.CStaticBox*)GetComponent("sttEnablePoint")
    m_pSttEnablePoint.SetText(GetDisplayStringManager().GetString("DST_PORTAL_ICON_ENABLE"))


    m_ppnlStartPoint = (gui.CPanel*)GetComponent("pnlStartPoint")
    m_ppnlTownPoint = (gui.CPanel*)GetComponent("pnlTownPoint")
    m_ppnlCampPoint = (gui.CPanel*)GetComponent("pnlCampPoint")


    m_pcbbSearchWorld = (gui.CComboBox*)GetComponent("cbbSearchWorld")
    m_pcbbSearchWorld.AddItem(GetDisplayStringManager().GetString("DST_PORTAL_MAINWORLD"))
    m_pcbbSearchWorld.AddItem(GetDisplayStringManager().GetString("DST_PORTAL_FEARLAND"))
    m_pcbbSearchWorld.SelectItem(0)

    m_slotSearchWorldSelect = m_pcbbSearchWorld.SigSelected().Connect(self, CPortalGui.OnSearchWorldSelect)
    m_slotSearchWorldToggled = m_pcbbSearchWorld.SigListToggled().Connect(self, CPortalGui.OnSearchWorldToggled)


    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CPortalGui.OnMouseMove)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CPortalGui.OnMouseUp)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CPortalGui.OnPaint)

    m_slotBtnExit = m_pBtnExit.SigClicked().Connect(self, CPortalGui.OnClickExitBtn)

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventPortalAddReq)
    LinkMsg(g_EventPortalAddRes)
    LinkMsg(g_EventPortalRes)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventPortalInfoRes)

    # Set the location information of the portals.
    SetupPortalInfo()

    m_pThis.SetPriority(dDIALOGPRIORITY_PORTAL)

    Show(False)

    return True

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventPortalAddReq)
    UnLinkMsg(g_EventPortalAddRes)
    UnLinkMsg(g_EventPortalRes)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventPortalInfoRes)

    for each(PAIRPortalInfo pair in m_mapPortalInfo)
        NTL_DELETE(pair.second)
    m_mapPortalInfo.clear()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()


def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if bOpen:
        UpdatePortalInfo()
        m_bTeleportSuccess = False  # Flag to determine whether it will be closed with a close button when closed or closed with a portal
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_PORTAL:
            GetInfoWndManager().ShowInfoWindow(False)

        if not m_bTeleportSuccess:  # Do not remove the camera when closing it with the portal.
            Logic_CancelNpcFacing()

        GetMsgBoxManager().DeleteMsgBox( "DST_PORTAL_CONFIRM" )

    return True

def HandleEvents(self, pMsg) -> "VOID":
    if pMsg.Id == g_EventNPCDialogOpen:  # Dialog Open
        pData = SDboNpcDialogOpen(pMsg.pData)

        if pData.eDialog != DIALOG_PORTAL:
            return

        if GetDialogManager().IsOpenDialog(DIALOG_PORTAL):
            return

        m_hNPCSerialID = pData.hSerialId

        SetCurrentPortalIndex(m_hNPCSerialID)

        GetDialogManager().OpenDialog(DIALOG_PORTAL, m_hNPCSerialID)
    elif pMsg.Id == g_EventDialog:  # Processing for Dialog Fail
        pData = SDboEventDialog(pMsg.pData)
        if pData.iDestDialog == DIALOG_PORTAL:
            if pData.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
                Logic_CancelNpcFacing()

                GetDialogManager().CloseDialog(DIALOG_PORTAL)
            elif pData.iType == DIALOGEVENT_NPC_BYEBYE:
                GetDialogManager().CloseDialog(DIALOG_PORTAL)
    #else if(pMsg.Id == g_EventPortalInfoRes)    // load portal info
    #{
    #    SNtlEventPortalInfoRes* pData = reinterpret_cast<SNtlEventPortalInfoRes*>(pMsg.pData);
    #

    #}
    elif pMsg.Id == g_EventPortalAddReq:
        pData = SNtlEventPortalAddReq(pMsg.pData)

        pNPC = GetNtlSobManager().GetSobObject(pData.hNPCSerailID)
        if not pNPC:
            return

        pNPCAttr = pNPC.GetSobAttr()

        m_hNPCPortalAddSerialID = pData.hNPCSerailID

        if HasPortalRegistered(pNPCAttr.GetNpcTbl().contentsTblidx) == False:
            GetDboGlobal().GetGamePacketGenerator().SendPortalAddReq(pData.hNPCSerailID)
    elif pMsg.Id == g_EventPortalAddRes:  # Responding to new portal registration
        pData = SNtlEventPortalAddRes(pMsg.pData)

        if m_mapPortalInfo.find(pData.portalID) != m_mapPortalInfo.end():
            pInfo = m_mapPortalInfo[pData.portalID]
            pInfo.m_bRegist = True

            if pInfo.m_bCamp:
                pInfo.m_eIconType = E_PORTAL_ICON_CAMP_ENABLE
            else:
                pInfo.m_eIconType = E_PORTAL_ICON_TOWN_ENABLE

            GetAlarmManager().AlarmMessage("DST_PORTAL_ADD_NOTIFY")

            #play effect TO DO
            pNPC = GetNtlSobManager().GetSobObject(m_hNPCPortalAddSerialID)
            if not pNPC:
                return

            pSobProxy = pNPC.GetSobProxy()
            vOffset: "RwV3d" = None
            CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, 0.0)
            pSobProxy.CreatePLChildEffect("GME_PORTAL_NPC_001", vOffset)
    elif pMsg.Id == g_EventPortalRes:  # Responding to Actual Portal Requests
        pData = SNtlEventPortalRes(pMsg.pData)

        m_bTeleportSuccess = True
        GetDialogManager().CloseDialog(DIALOG_PORTAL)

def SetupPortalInfo(self) -> "VOID":
    # Place portal icons at the set location.
    m_mapPortalInfo.clear()

    pPortalTable = API_GetTableContainer().GetPortalTable()
    if not pPortalTable:
        return

    pPortalData = None
    for e in :TABLEIT it = pPortalTable.Begin(); it != pPortalTable.End(); it += 1:

        pPortalData = (*it).second
        if pPortalData:
            pPortalInfo = NTL_NEW SPortalInfo()
            pPortalInfo.m_nIndex = pPortalData.tblidx
            pPortalInfo.worldId = pPortalData.worldId

            # check if avatar has portal registered
            if HasPortalRegistered(pPortalData.tblidx) == False:
                pPortalInfo.m_bRegist = False
                pPortalInfo.m_eIconType = MAX_ICON_TYPE_NOT
            else:
                pPortalInfo.m_bRegist = True

                # check wether is camp or town
                if pPortalData.byGrade == E_PORTAL_GRADE_CAMP:
                    pPortalInfo.m_eIconType = E_PORTAL_ICON_CAMP_ENABLE
                    pPortalInfo.m_bCamp = True
                else:
                    pPortalInfo.m_eIconType = E_PORTAL_ICON_TOWN_ENABLE
                    pPortalInfo.m_bCamp = False

            m_mapPortalInfo[pPortalInfo.m_nIndex] = pPortalInfo

    # Create surfaces to be used for ICON. (Surface when index + 1 is active)
    m_aSurIcon[E_PORTAL_ICON_START_POINT] = CNtlPLGuiManager.GetInstance().GetSurfaceManager().GetSurface("Portal.srf", "srfIconStartPoint")
    m_aSurIcon[E_PORTAL_ICON_START_POINT_FOCUS] = CNtlPLGuiManager.GetInstance().GetSurfaceManager().GetSurface("Portal.srf", "srfIconStartPointFoc")

    m_aSurIcon[E_PORTAL_ICON_CAMP_ENABLE] = CNtlPLGuiManager.GetInstance().GetSurfaceManager().GetSurface("Portal.srf", "srfIconCampPoint")
    m_aSurIcon[E_PORTAL_ICON_CAMP_ENABLE_FOCUS] = CNtlPLGuiManager.GetInstance().GetSurfaceManager().GetSurface("Portal.srf", "srfIconCampPointFoc")

    m_aSurIcon[E_PORTAL_ICON_TOWN_ENABLE] = CNtlPLGuiManager.GetInstance().GetSurfaceManager().GetSurface("Portal.srf", "srfIconTownPoint")
    m_aSurIcon[E_PORTAL_ICON_TOWN_ENABLE_FOCUS] = CNtlPLGuiManager.GetInstance().GetSurfaceManager().GetSurface("Portal.srf", "srfIconTownPointFoc")


def UpdatePortalInfo(self) -> "VOID":
    pPortalData = API_GetTableContainer().GetPortalTable().FindData(m_nCurrIdx)
    if not pPortalData:
        return

    #show map surface
    # check if fear land
    if pPortalData.worldId == FEARLAND_ID:
        m_nCurrentWorldSearch = E_PORTAL_SEARCH_FEARLAND
        SetWorldMapSurface()

        m_pcbbSearchWorld.SelectItem(E_PORTAL_SEARCH_FEARLAND)
    else:
        m_nCurrentWorldSearch = E_PORTAL_SEARCH_WORLD
        SetWorldMapSurface()

        m_pcbbSearchWorld.SelectItem(E_PORTAL_SEARCH_WORLD)

    # Update the information of portal icons. (To match your current position)

    # 0. Verify that the portal is currently selected.
    # 1. Make sure it is a registered portal.
    # 2. Check if the portal is connected to the current point.

    UpdatePortalIcon()

# Displays a tooltip when the mouse hovers over the icon.
def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    nX += m_pThis.GetPosition().left
    nY += m_pThis.GetPosition().top

    rect: "CRectangle" = None
    pSelectPortal = None

    for each(PAIRPortalInfo pair in m_mapPortalInfo)
        if pair.second.m_eIconType == MAX_ICON_TYPE_NOT:
            continue

        pair.second.m_surIcon.GetRect(rect)

        if not pSelectPortal and rect.PtInRect(nX, nY):
            pPortalData = API_GetTableContainer().GetPortalTable().FindData(pair.first)
            if not pPortalData:
                return

            pSelectPortal = pair.second

            if m_nSelectIdx != pair.second.m_nIndex:
                m_nSelectIdx = pair.second.m_nIndex

                # Change the surface.
                if pair.second.m_eIconType == E_PORTAL_ICON_START_POINT or pair.second.m_eIconType == E_PORTAL_ICON_CAMP_ENABLE or pair.second.m_eIconType == E_PORTAL_ICON_TOWN_ENABLE:
                    pair.second.m_eIconType = (pair.second.m_eIconType + 1)
                    pair.second.m_surIcon.SetSurface(m_aSurIcon[pair.second.m_eIconType])
                    pair.second.m_surIcon.SetRect(rect)

                    Logic_PlayGUISound( GSD_SYSTEM_POTAL_ICON_MOUSE_OVER )

            # Pass it to the tooltip object as a structure. (There is only one argument.)
            sPortalToolTip: "SPortalTooltip" = None
            sPortalToolTip.nPortalID = pair.second.m_nIndex
            sPortalToolTip.ePortalIconType = pair.second.m_eIconType
            sPortalToolTip.nZenny = pair.second.m_nZenny
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_PORTAL, rect.left, rect.top, (VOID*)&sPortalToolTip, DIALOG_PORTAL)
        else:
            # If there is an existing icon whose surface has been changed, it returns it
            if pair.second.m_eIconType == E_PORTAL_ICON_START_POINT_FOCUS or pair.second.m_eIconType == E_PORTAL_ICON_CAMP_ENABLE_FOCUS or pair.second.m_eIconType == E_PORTAL_ICON_TOWN_ENABLE_FOCUS:
                pair.second.m_eIconType = (pair.second.m_eIconType - 1)
                pair.second.m_surIcon.SetSurface(m_aSurIcon[pair.second.m_eIconType])
                pair.second.m_surIcon.SetRect(rect)

    if not pSelectPortal and GetInfoWndManager().GetRequestGui() == DIALOG_PORTAL:
        m_nSelectIdx = None
        GetInfoWndManager().ShowInfoWindow(False)

# Called when you click a point on the map.
def OnMouseUp(self, key) -> "VOID":
    if m_nSelectIdx <= 0 or m_nSelectIdx == m_nCurrIdx or m_mapPortalInfo[m_nSelectIdx].m_eIconType != E_PORTAL_ICON_CAMP_ENABLE_FOCUS and m_mapPortalInfo[m_nSelectIdx].m_eIconType != E_PORTAL_ICON_TOWN_ENABLE_FOCUS:
        return

    nPoint = FindPointIndex(m_nCurrIdx, m_nSelectIdx)
    if nPoint < 0:
        return

    pInfo = m_mapPortalInfo[m_nSelectIdx]

    data: "sMsgBoxData" = None
    data.hHandle = m_hNPCSerialID
    data.byIndex = nPoint

    # Get the name.
    pPortalData = API_GetTableContainer().GetPortalTable().FindData(pInfo.m_nIndex)
    if not pPortalData:
        return

    wstrMapName = API_GetTableContainer().GetTextAllTable().GetMapNameTbl().GetText(pPortalData.dwPointName)

    GetInfoWndManager().ShowInfoWindow(False)
    GetAlarmManager().FormattedAlarmMessage("DST_PORTAL_CONFIRM", False, data, Logic_FormatZeni(pInfo.m_nZenny), wstrMapName.c_str())


def OnPaint(self) -> "VOID":
    for each(PAIRPortalInfo pair in m_mapPortalInfo)
        if pair.second.m_eIconType != MAX_ICON_TYPE_NOT:
            pair.second.m_surIcon.Render()

#/ Check whether the current portal location is registered, and register if it is not registered.
#/ Returns True if it is already registered, False if it is not registered yet
def CheckRegist(self, hNPCSerialID) -> "RwBool":
    # 1. Get the current Portal Index from the NPC table.
    pNPC = GetNtlSobManager().GetSobObject(hNPCSerialID)
    if not pNPC:
        return False

    pNPCAttr = pNPC.GetSobAttr()

    # Get the portal ID of the NPC from the NPC table.
    m_nCurrIdx = pNPCAttr.GetNpcTbl().contentsTblidx

    # 2. Make sure that it is registered on the server.
    if IsRegist(m_nCurrIdx):
        return True

def OnClickExitBtn(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_PORTAL)

def OnSearchWorldSelect(self, nIndex) -> "VOID":
    bUpdate = True

    if nIndex == E_PORTAL_SEARCH_WORLD and m_nCurrentWorldSearch != E_PORTAL_SEARCH_WORLD:  # select srfPortalMap
        m_nCurrentWorldSearch = E_PORTAL_SEARCH_WORLD
    elif nIndex == E_PORTAL_SEARCH_FEARLAND and m_nCurrentWorldSearch != E_PORTAL_SEARCH_FEARLAND:  # select srfFearLandPortalMap
        m_nCurrentWorldSearch = E_PORTAL_SEARCH_FEARLAND
    else:
        bUpdate = False

    if bUpdate == False:
        return

    # update map
    SetWorldMapSurface()

    # update portal icons
    UpdatePortalIcon()

def OnSearchWorldToggled(self, bToggled, pComponent) -> "VOID":
    if bToggled:
        pComponent.Raise()
    else:
        pass  # TODO(snake): port the rest of this


def IsRegist(self, nPortalID) -> "RwBool":
    if m_mapPortalInfo.find(nPortalID) == m_mapPortalInfo.end():
        return False

    return m_mapPortalInfo[nPortalID].m_bRegist

def IsConnect(self, nPortalID, nZenny) -> "RwBool":
    pPortalData = API_GetTableContainer().GetPortalTable().FindData(m_nCurrIdx)

    for i in range(0, DBO_MAX_POINT_PORTAL):
        if nPortalID == pPortalData.aPoint[i]:
            nZenny = pPortalData.adwPointZenny[i]
            return True

    return False

# 현재 포탈 테이블에서 타겟 포탈 포인트의 인덱스를 찾아서 반환한다.
# Return : 0 ~ 7 사이의 인덱스 번호, 찾지 못한 경우에는 -1을 리턴
def FindPointIndex(self, nCurrPortalID, nTargetPortalID) -> "RwInt32":
    pPortalData = API_GetTableContainer().GetPortalTable().FindData(nCurrPortalID)
    if not pPortalData:
        return -1

    for i in range(0, DBO_MAX_POINT_PORTAL):
        if nTargetPortalID == pPortalData.aPoint[i]:
            return i

    return -1

def SetCurrentPortalIndex(self, hNPCSerialID) -> None:
    # 1. Get the current Portal Index from the NPC table.
    pNPC = GetNtlSobManager().GetSobObject(hNPCSerialID)
    if not pNPC:
        return

    pNPCAttr = pNPC.GetSobAttr()

    # Get the portal ID of the NPC from the NPC table.
    m_nCurrIdx = pNPCAttr.GetNpcTbl().contentsTblidx

def SetWorldMapSurface(self) -> None:
    # remove current surface
    m_pThis.GetSurface().clear()


    # add new surface
    m_pThis.AddSurface(m_srfPortalMap[m_nCurrentWorldSearch])

def HasPortalRegistered(self, portalid) -> "bool":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    for i in range(0, NTL_PORTAL_MAX_COUNT):
        if pAvatarInfo.aPortalID[i] == portalid:
            return True
        elif pAvatarInfo.aPortalID[i] == INVALID_BYTE:
            return False

    return False

def UpdatePortalIcon(self) -> None:
    pPortalData = None

    for each(PAIRPortalInfo pair in m_mapPortalInfo)
        pPortalInfo = pair.second
        if not pPortalInfo:
            continue

        bSetRect = False

        pPortalInfo.m_nZenny = 0
        pPortalInfo.m_eIconType = MAX_ICON_TYPE_NOT

        if IsRegist(pPortalInfo.m_nIndex):
            # check if current selected point
            if (m_nCurrentWorldSearch == E_PORTAL_SEARCH_WORLD and pPortalInfo.worldId != FEARLAND_ID) or (m_nCurrentWorldSearch == E_PORTAL_SEARCH_FEARLAND and pPortalInfo.worldId == FEARLAND_ID):
                if pPortalInfo.m_nIndex == m_nCurrIdx:  # Current point
                    pPortalInfo.m_eIconType = E_PORTAL_ICON_START_POINT

                    # Set the icon.
                    pPortalInfo.m_surIcon.SetSurface(m_aSurIcon[pPortalInfo.m_eIconType])
                    bSetRect = True

            if bSetRect == False and IsConnect(pPortalInfo.m_nIndex, pPortalInfo.m_nZenny):
                if m_nCurrentWorldSearch == E_PORTAL_SEARCH_WORLD:
                    if pPortalInfo.worldId != FEARLAND_ID:  # if portal info is not from fear land
                        if pPortalInfo.m_nIndex == m_nCurrIdx:  # Current point
                            pPortalInfo.m_eIconType = E_PORTAL_ICON_START_POINT
                        elif pPortalInfo.m_bCamp == True:  # check wether is camp or town
                            pPortalInfo.m_eIconType = E_PORTAL_ICON_CAMP_ENABLE
                        else:
                            pPortalInfo.m_eIconType = E_PORTAL_ICON_TOWN_ENABLE

                        # Set the icon.
                        pPortalInfo.m_surIcon.SetSurface(m_aSurIcon[pPortalInfo.m_eIconType])
                        bSetRect = True
                elif m_nCurrentWorldSearch == E_PORTAL_SEARCH_FEARLAND:  # if we switched to fear map
                    if pPortalInfo.worldId == FEARLAND_ID:  # if portal info is from fear land
                        if pPortalInfo.m_nIndex == m_nCurrIdx:  # Current point
                            pPortalInfo.m_eIconType = E_PORTAL_ICON_START_POINT
                        elif pPortalInfo.m_bCamp == True:  # check wether is camp or town
                            pPortalInfo.m_eIconType = E_PORTAL_ICON_CAMP_ENABLE
                        else:
                            pPortalInfo.m_eIconType = E_PORTAL_ICON_TOWN_ENABLE

                        # Set the icon.
                        pPortalInfo.m_surIcon.SetSurface(m_aSurIcon[pPortalInfo.m_eIconType])
                        bSetRect = True
                else:
                    pass  # TODO(snake): port the rest of this
                    # rip


            if bSetRect:
                pPortalData = API_GetTableContainer().GetPortalTable().FindData(pPortalInfo.m_nIndex)
                if pPortalData:
                    pPortalInfo.m_surIcon.SetRectWH(m_pThis.GetPosition().left + pPortalData.vMap.x - (pair.second.m_surIcon.GetWidth() * 0.5), m_pThis.GetPosition().top + pPortalData.vMap.z - (pair.second.m_surIcon.GetHeight() * 0.5), pair.second.m_surIcon.GetWidth(), pair.second.m_surIcon.GetHeight())
