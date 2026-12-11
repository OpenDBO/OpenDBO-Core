# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/IconMoveManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/IconMoveManager.cpp` (210 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLDef import *  # noqa: F403 (it is fine)

# Simulation
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlPacketLockManager import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)

# Gui
from gui_texture import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)

# Dbo
from DboEventGenerator import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)


CIconMoveManager* CIconMoveManager.m_pInstance = None

def __init__(self, arg1):
    m_bActive = False
    m_hSrcSerial = INVALID_SERIAL_ID
    m_eSrcPlace = PLACE_NONE
    m_uiSrcSlotIdx = 0
    m_uiStackCount = 0
    m_surIcon.SetSize( ICONPICKUP_SIZE, ICONPICKUP_SIZE )
    m_surIcon.GetSurface().m_SnapShot.UVs[0] = 0.01
    m_surIcon.GetSurface().m_SnapShot.UVs[1] = 0.01
    m_surIcon.GetSurface().m_SnapShot.UVs[2] = 0.99
    m_surIcon.GetSurface().m_SnapShot.UVs[3] = 0.99
    m_ExData1 = 0
    m_ExData2 = 0
    m_ExData3 = 0
    m_ExData4 = 0
    m_ExData5 = 0

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self, pGuiManager) -> "VOID":
    if not m_pInstance:
        m_pInstance = NTL_NEW CIconMoveManager
        NTL_ASSERT( m_pInstance, "CIconMoveManager::CreateInstance : Instance Allocate Fail" )

        m_pInstance.m_slotCaptureEndMouseDown = pGuiManager.SigCaptureEndMouseDown().Connect( m_pInstance, CIconMoveManager.OnCaptureEndMouseDown )

        m_pInstance.LinkMsg( g_EventSkillInit, None, 0x9000 )
        m_pInstance.LinkMsg( g_EventSobItemDelete )
        m_pInstance.LinkMsg( g_EventGameServerChangeOut )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        m_pInstance.UnLinkMsg( g_EventSkillInit )
        m_pInstance.UnLinkMsg( g_EventSobItemDelete )
        m_pInstance.UnLinkMsg( g_EventGameServerChangeOut )

        NTL_DELETE( m_pInstance )

def GetInstance(self, arg1) -> "CIconMoveManager":
    return m_pInstance

def IsEnable(self, arg1) -> "RwBool":
    if API_GetSLPacketLockManager().IsLockType( CNtlPacketLockManager.LT_ITEM | CNtlPacketLockManager.LT_ZENNY ):
        return False

    return True

def IsActiveZenny(self, arg1) -> "RwBool":
    if IsActive():
        if m_eSrcPlace >= PLACE_ZENNY_FIRST and m_eSrcPlace <= PLACE_ZENNY_LAST:
            return True

    return False

def IconMovePickUp(self, hSrcSerial, eSrcPlace, uiSrcSlotIdx, uiStackCount, pTexture, EXData1=0 */, EXData2=0 */, EXData3=0 */, EXData4=0 */, EXData5=0 */) -> "RwBool":
    if not IsEnable():
        return False

    if m_bActive:
        IconMoveEnd()

    GetInfoWndManager().ShowInfoWindow( False )
    GetPopupManager().AllPopupClose()

    m_bActive = True
    m_hSrcSerial = hSrcSerial
    m_eSrcPlace = eSrcPlace
    m_uiSrcSlotIdx = uiSrcSlotIdx
    m_uiStackCount = uiStackCount
    m_surIcon.SetTexture( gui.CTexture( pTexture ) )
    m_ExData1 = EXData1
    m_ExData2 = EXData2
    m_ExData3 = EXData3
    m_ExData4 = EXData4
    m_ExData5 = EXData5

    CDboEventGenerator.IconMoveClick( True )

    Logic_PlayGUISound(GSD_SYSTEM_ICON_SELECT)

    return True

def IconMovePutDown(self, eDestPlace, hDestParentSerial, uiDestSlotIdx) -> "RwBool":
    if not IsEnable():
        return False

    GetInfoWndManager().ShowInfoWindow( False )
    return Logic_ItemMoveProc( m_hSrcSerial, m_eSrcPlace, m_uiSrcSlotIdx, eDestPlace, hDestParentSerial, uiDestSlotIdx, m_uiStackCount)

def IconMoveEnd(self, arg1) -> "VOID":
    m_bActive = False

    CDboEventGenerator.IconMoveClick( False )
    CDboEventGenerator.PickedUpHide( m_eSrcPlace )

    m_surIcon.UnsetTexture()
    m_hSrcSerial = INVALID_SERIAL_ID
    m_eSrcPlace = PLACE_NONE
    m_uiSrcSlotIdx = 0
    m_uiStackCount = 0
    m_ExData1 = 0
    m_ExData2 = 0
    m_ExData3 = 0
    m_ExData4 = 0
    m_ExData5 = 0

def Render(self, arg1) -> "VOID":
    if m_bActive:
        m_surIcon.SetCenterPosition(CMouse.GetX(), CMouse.GetY())
        m_surIcon.Render( True )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventSobItemDelete:
        pData = SNtlEventSobItemDelete( msg.pData )

        if m_bActive and m_hSrcSerial == pData.hItemSerialId:
            IconMoveEnd()
    elif msg.Id == g_EventSkillInit:
        if GetNtlSLGlobal().GetSobAvatar().GetSkillContainer().GetSkillSlotIdx( m_hSrcSerial ) != -1 and m_bActive:
            IconMoveEnd()
    elif msg.Id == g_EventGameServerChangeOut:
        if m_bActive:
            IconMoveEnd()

def OnCaptureEndMouseDown(self, key) -> "VOID":
    if m_bActive:
        if key.m_nID == UD_RIGHT_BUTTON:
            IconMoveEnd()
