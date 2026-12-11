# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/InterfaceShakeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/InterfaceShakeGui.cpp` (349 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from InterfaceShakeGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)

# gui
from gui_guimanager import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)

# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

#
# \brief 생성자
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_nOldMouseX = 0
    m_nMouseX = 0
    m_nTrackValue = 0
    m_nOffsetX = 0
    m_nTrackMin = 0
    m_nTrackMax = 0
    m_dwLeftKey = 0
    m_dwRightKey = 0

    m_bMouseToggle = False
    m_bKeyToggle = False
    m_bComplete = False

    m_pPgbTrack = None
    m_slotKeyDown = None

    m_fElapsedTime = 0.0
    m_fShakeElapsedTime = 0.0
    m_fKeyDownElapsedTime = 0.0

#
# \brief 소멸자
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION( "CInterfaceShakeGui::Create" )

    if not CNtlPLGui.Create("", dSHAKE_FILE_SURFACE , dSHAKE_FILE_FRAME ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pPgbTrack = (gui.CProgressBar*)GetComponent( "pgbTrack" )
    m_pPanTrack = (gui.CPanel*)GetComponent( "pnlTrackBack" )
    m_pPgbTrack.GetRange( m_nTrackMin, m_nTrackMax )

    # Priority
    m_pThis.SetPriority( dDIALOGPRIORITY_DEFAULT )

    #m_pFlashLeftArrow = (gui::CFlash*)GetComponent( "flaLeftKey" );
    #m_pFlashRightArrow = (gui::CFlash*)GetComponent( "flaRightKey" );
    m_pFlashMouseBack = (gui.CFlash*)GetComponent( "flaMouseBack" )

    #m_pBtnLeftKey = (gui::CButton*)GetComponent( "btnLeftKey" );
    #m_pBtnRightKey = (gui::CButton*)GetComponent( "btnRightKey" );
    m_pStbMouse = (gui.CStaticBox*)GetComponent( "stbMouse" )

    Show( False )

    # Link
    LinkMsg( g_EventKnockDownNfy, 0 )
    LinkMsg( g_EventKnockDownWakeUpNfy, 0 )

    NTL_RETURN( True )

#
# \brief Destroy
def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CInterfaceShakeGui::Destroy" )

    # Unlink
    UnLinkMsg( g_EventKnockDownWakeUpNfy )
    UnLinkMsg( g_EventKnockDownNfy )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \brief HandleEvents
def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CInterfaceShakeGui::HandleEvents")

    # 넉다운이 되었다는 Notify
    if msg.Id == g_EventKnockDownNfy:
        # 인터페이스를 띄운다.
        GetDialogManager().OpenDialog( DIALOG_INTERFACE_SHAKE )
    # 넉다운이 풀렸다는 Notify ( 인터페이스 UI가 열려 있는 상황에서만 받아서 처리 )
    elif msg.Id == g_EventKnockDownWakeUpNfy and GetDialogManager().IsOpenDialog( DIALOG_INTERFACE_SHAKE ):
        # 인터페이스를 닫는다.
        GetDialogManager().CloseDialog( DIALOG_INTERFACE_SHAKE )

    NTL_RETURNVOID()

#
# \brief SwitchDialog
# DialogManager에서 OpenDialog나 CloseDialog를 해줬을 경우 실행 된다.
# \param bOpen Open = TRUE / Close = FALSE
# \return 성공여부
def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen == True:
        ShowInterface()
    elif bOpen == False:
        CloseInterface()

    return 1

#
# \brief Update
# \param fElapsed 경과시간
def Update(self, fElapsed) -> "VOID":
    # 시간 증가
    m_fElapsedTime += fElapsed
    m_fShakeElapsedTime += fElapsed
    m_fKeyDownElapsedTime += fElapsed
    m_fElapsedShakeTime += fElapsed

    # 플래쉬 업데이트
    m_pFlashMouseBack.Update( fElapsed )

    # 마우스 위치 갱신
    m_nMouseX = CMouse.GetX()  # 현재 마우스
    m_nOffsetX = (m_nMouseX - m_nOldMouseX)  # 이전 마우스에서 증가값 구하기
    m_nOldMouseX = m_nMouseX  # 이전 마우스는 현재의 마우스가 된다.

    # True 우측, False 좌측
    if m_bMouseToggle:
        if m_nOffsetX > dSHAKE_MOVE_DISTANCE:
            ProgressUpdateFromMouse()
            m_bMouseToggle = False
            m_pStbMouse.SetPosition( dSHAKE_MOUSE_LEFT_X, dSHAKE_MOUSE_Y )
    else:
        if m_nOffsetX < -dSHAKE_MOVE_DISTANCE:
            ProgressUpdateFromMouse()
            m_bMouseToggle = True
            m_pStbMouse.SetPosition( dSHAKE_MOUSE_RIGHT_X, dSHAKE_MOUSE_Y )

    # ProgressBar Set
    m_pPgbTrack.SetPos( m_nTrackValue )

    # Todo : Time Over
    if m_fElapsedTime > dSHAKE_MAX_WAKEUP:
        GetDialogManager().CloseDialog( DIALOG_INTERFACE_SHAKE )

    # ProgressBar의 Max에 다다르면 성공
    if m_nTrackValue >= m_nTrackMax and m_bComplete == False:
        m_bComplete = True

    # 성공 하면 패킷을 날려주고 Dialog를 닫아야 한다.
    if m_bComplete:
        # 성공했더라도 최소 시간이 안되면 기다린다.
        if m_fElapsedTime < dSHAKE_MIN_WAKEUP:
            return

        # KnockDown의 회복 패킷
        GetDboGlobal().GetGamePacketGenerator().SendCharKnockDownReleaseNfy()

        # Dialog를 닫아준다.
        GetDialogManager().CloseDialog( DIALOG_INTERFACE_SHAKE )

#
# \brief 마우스로 인한 ProgressBar 증가
def ProgressUpdateFromMouse(self) -> "VOID":
    # 이득
    if m_fShakeElapsedTime < dSHAKE_MOUSE_FIRSTTIME:
        m_nTrackValue += dSHAKE_ADVANTAGE_FIRST
    elif m_fShakeElapsedTime < dSHAKE_MOUSE_SECONDTIME:
        m_nTrackValue += dSHAKE_ADVANTAGE_SECOND
    else:
        m_nTrackValue += dSHAKE_ADVANTAGE_THIRD

    # 마우스 흔들기 경과시간 초기화 & 마우스 Offset 초기화
    m_fShakeElapsedTime = 0.0
    m_nOffsetX = 0

    # 제한
    if m_nTrackValue > m_nTrackMax:
        m_nTrackValue = m_nTrackMax

#
# \brief 키보드로 인한 ProgressBar 증가
def ProgressUpdateFromKeyboard(self) -> "VOID":
    # 이득
    if m_fKeyDownElapsedTime < dSHAKE_KEYBOARD_FIRSTTIME:
        m_nTrackValue += dSHAKE_ADVANTAGE_FIRST
    elif m_fKeyDownElapsedTime < dSHAKE_KEYBOARD_SECONDTIME:
        m_nTrackValue += dSHAKE_ADVANTAGE_SECOND
    else:
        m_nTrackValue += dSHAKE_ADVANTAGE_THIRD

    # KeyDown 경과시간 초기화
    m_fKeyDownElapsedTime = 0.0

    # Track 값 제한
    if m_nTrackValue > m_nTrackMax:
        m_nTrackValue = m_nTrackMax

#
# \brief UI를 열고 필요한 정보를 초기화한다.
def ShowInterface(self, arg1) -> "VOID":
    m_nMouseX = CMouse.GetX()
    m_nOldMouseX = m_nMouseX
    m_nTrackValue = 0
    m_nOffsetX = 0
    m_bMouseToggle = False
    m_bKeyToggle = False
    m_bComplete = False
    m_fElapsedTime = 0.0
    m_fShakeElapsedTime = 0.0
    m_fKeyDownElapsedTime = 0.0
    m_dwLeftKey = GetInputActionMap().FindKey( ACTION_AVATAR_LEFTTURN ) & 0xFF
    m_dwRightKey = GetInputActionMap().FindKey( ACTION_AVATAR_RIGHTTURN ) & 0xFF

    GetNtlGuiManager().AddUpdateFunc( self )

    m_pFlashMouseBack.RestartMovie()

    Show( True )

#
# \brief UI를 닫아주며 해제해줘야 하는 일들을 수행한다.
def CloseInterface(self, arg1) -> "VOID":
    m_slotKeyDown = 0
    m_slotKeyUp = 0

    GetNtlGuiManager().RemoveUpdateFunc( self )

    Show( False )

#
# \brief OnKeyDown
# 콜백으로 다이얼로그 매니저의 SigCaptureKeyDown에 연결된 함수
def OnKeyDown(self, pComponent, pDevice, key) -> "VOID":
    if key.m_dwVKey == m_dwLeftKey:
        m_pBtnLeftKey.Enable( False )
        if m_bKeyToggle:
            ProgressUpdateFromKeyboard()
            m_bKeyToggle = False
    elif key.m_dwVKey == m_dwRightKey:
        m_pBtnRightKey.Enable( False )
        if not m_bKeyToggle:
            ProgressUpdateFromKeyboard()
            m_bKeyToggle = True

#
# \brief OnKeyUp
# 콜백으로 다이얼로그 매니저의 SigCaptureKeyUp에 연결된 함수
def OnKeyUp(self, pComponent, pDevice, key) -> "VOID":
    if key.m_dwVKey == m_dwLeftKey:
        m_pBtnLeftKey.Enable( True )
    elif key.m_dwVKey == m_dwRightKey:
        m_pBtnRightKey.Enable( True )
