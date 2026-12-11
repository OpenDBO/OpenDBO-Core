# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBGambleResult.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBGambleResult.cpp` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBGambleResult import *  # noqa: F403 (it is fine)

# Core
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# Shared
from NtlResultCode import *  # noqa: F403 (it is fine)

# Gui
from gui_guimanager import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# Dbo
from DialogPriority import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)

#
# \brief Construction
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    ,m_pBtnClose(None)
,m_pPnlSlot(None)
,m_pStbMessage(None)


#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTBGambleResultGui::Create" )

    if not CNtlPLGui.Create("", "gui\\TBGambleResult.srf", "gui\\TBGambleResult.frm" ):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pBtnClose = (gui.CButton*)GetComponent( "btnClose" )
    m_pPnlSlot = (gui.CPanel*)GetComponent( "panSlot" )
    m_pStbMessage = (gui.CStaticBox*)GetComponent( "stbMessage" )

    m_pThis.SetPriority( dDIALOGPRIORITY_TBGAMBLERESULT )

    m_sgGambleItem.Create( m_pThis, DIALOG_TBGAMBLERESULT, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
    m_pStbMessage.SetText( GetDisplayStringManager().GetString( "DST_GAMBLE_GUIDE_RESULT" ) )

    m_slotMove = m_pThis.SigMove().Connect( self, CTBGambleResultGui.OnMove )
    m_slotPaint = m_pPnlSlot.SigPaint().Connect( self, CTBGambleResultGui.OnPaint )
    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect( self, CTBGambleResultGui.OnClickedBtnClose )

    LinkMsg( g_EventShopGambleBuyRes )

    Show( False )

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTBGambleResultGui::Destroy")

    m_sgGambleItem.Destroy()

    UnLinkMsg( g_EventShopGambleBuyRes )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \brief HandleEvents
# \param msg		(RWS::CMsg&) 이벤트 메시지 구조체
def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTBGambleResultGui::HandleEvents")

    if msg.Id == g_EventShopGambleBuyRes:
        pResult = SDboEventShopGambleBuyRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            SetGambleItem( pResult.hItem )
            if not GetDialogManager().IsOpenDialog( DIALOG_TBGAMBLERESULT ):
                GetDialogManager().OpenDialog( DIALOG_TBGAMBLERESULT )

    NTL_RETURNVOID()

#
# \brief Dialog manager에서 Show/Hide 해주는 interface
def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    return True

#
# \brief Gui의 Slot에 겜블된 아이템의 아이콘을 정의한다.
def SetGambleItem(self, hItemHandle) -> "VOID":
    if hItemHandle == INVALID_SERIAL_ID:
        NTL_ASSERT( 0, "CTBGambleResultGui::SetGambleItem - Invalid item handle " )
        return

    m_sgGambleItem.Clear()
    m_sgGambleItem.SetSerialType( REGULAR_SLOT_ITEM_SOB )
    m_sgGambleItem.SetIcon( hItemHandle )

#
# \brief 현재의 부모 Dialog가 Move될때 호출
def OnMove(self, iOldX, iOldY) -> "VOID":
    rect = m_pPnlSlot.GetScreenRect()
    m_sgGambleItem.SetParentPosition( rect.left + 2, rect.top + 16 )

#
# \brief 현재의 부모 Dialog가 Paint 될때 호출
def OnPaint(self) -> "VOID":
    m_sgGambleItem.Paint()

#
# \brief 닫기 버튼을 클릭 했을 때
def OnClickedBtnClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_TBGAMBLERESULT )
