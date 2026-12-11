# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RankBoardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RankBoardGui.cpp` (348 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RankBoardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)

# shared
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

# RankBoard
from RankBattleBoard import *  # noqa: F403 (it is fine)
from TMQBoard import *  # noqa: F403 (it is fine)

#
# \brief 생성자
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    for i in range(0, eBOARD_NUMS):
        m_pBoard[i] = None
    m_eCurrentBoard = eBOARD_RANKBATTLE

    m_pBtnClose = None
    m_pCbbTitle = None
    m_pStbDataLoading = None

    m_slotClickedBtnClose = None
    m_slotToggledTitle = None

    m_fElapsedTime = 0.0
    m_bEnableButton = True

#
# \brief 소멸자
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION("CRankBoardGui::Create")

    if not CNtlPLGui.Create("", "gui\\RankingGui.srf" , "gui\\RankingGui.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pstbTitle = (gui.CStaticBox*)GetComponent("sttTitle")
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_RANKBOARD_TITLE"))
    m_pBtnClose = (gui.CButton*)GetComponent( "btnClose" )
    m_pCbbTitle = (gui.CComboBox*)GetComponent( "cbbTitle" )
    m_pStbDataLoading = (gui.CStaticBox*)GetComponent( "stbDataLoading" )
    m_pStbDataLoading.SetText( GetDisplayStringManager().GetString( "DST_RANKBOARD_BOARD_DATALOADING" ) )

    # Signal
    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect( self, CRankBoardGui.OnClickedBtnClose )
    m_slotToggledTitle = m_pCbbTitle.SigListToggled().Connect( self, CRankBoardGui.OnListToggledCbbTitle )
    m_slotClickedBtnTitle = m_pCbbTitle.GetButton().SigClicked().Connect( self, CRankBoardGui.OnClickedBtnTitle )
    m_slotSelectBoard = m_pCbbTitle.SigSelected().Connect( self, CRankBoardGui.OnSelectBoard )

    # ComboBox
    m_pCbbTitle.ClearAllItems()
    m_pCbbTitle.AddItem( GetDisplayStringManager().GetString( "DST_RANKBOARD_BOARD_TITLE_PVP" ) )
    m_pCbbTitle.SelectItem( 0 )

    # Show
    Show( False )

    # 게시판 생성
    m_pBoard[eBOARD_RANKBATTLE] = NTL_NEW CRankBattleBoard
    m_pBoard[eBOARD_RANKBATTLE].Create( eBOARD_RANKBATTLE, self )

    # m_pBoard[eBOARD_TMQ] = NTL_NEW CTMQBoard;
    # m_pBoard[eBOARD_TMQ]->Create( eBOARD_TMQ, this );

    # Link
    LinkMsg( g_EventRankBattleRankListRes, 0 )
    LinkMsg( g_EventRankBattleRankFindCharacterRes, 0 )
    LinkMsg( g_EventRankBattleRankCompareDayRes, 0 )
    LinkMsg( g_EventRankBoardDisable, 0 )

    LinkMsg( g_EventTMQRecordListRes, 0 )
    LinkMsg( g_EventTMQMemberListRes, 0 )


    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> "VOID":
    NTL_FUNCTION("CRankBoardGui::Destroy")

    if m_pBoard[eBOARD_RANKBATTLE]:
        m_pBoard[eBOARD_RANKBATTLE].Destroy()
        NTL_DELETE( m_pBoard[eBOARD_RANKBATTLE] )

    # if( m_pBoard[eBOARD_TMQ] )
    # {
    # m_pBoard[eBOARD_TMQ]->Destroy();
    # NTL_DELETE( m_pBoard[eBOARD_TMQ] );
    # }

    # UnLink
    UnLinkMsg( g_EventRankBattleRankListRes )
    UnLinkMsg( g_EventRankBattleRankFindCharacterRes )
    UnLinkMsg( g_EventRankBattleRankCompareDayRes )
    UnLinkMsg( g_EventRankBoardDisable )

    UnLinkMsg( g_EventTMQRecordListRes )
    UnLinkMsg( g_EventTMQMemberListRes )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \brief HandleEvents
def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CRankBoardGui::HandleEvents")

    # RankBattle Board
    if msg.Id == g_EventRankBattleRankListRes or msg.Id == g_EventRankBattleRankFindCharacterRes or msg.Id == g_EventRankBattleRankCompareDayRes:
        m_pBoard[eBOARD_RANKBATTLE].MessageProc( msg )
    if msg.Id == g_EventTMQRecordListRes or msg.Id == g_EventTMQMemberListRes:
        pass  # TODO(snake): port the rest of this
        #m_pBoard[eBOARD_TMQ]->MessageProc( msg );
    # 랭크보드를 Disable상태로 변환한다.
    elif msg.Id == g_EventRankBoardDisable:
        DisableAllButton()

    NTL_RETURNVOID()

#
# \brief SwitchDialog
def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen == True:
        # 버튼이 활성화된 상태라면 현재 페이지를 요청한다. (아니라면 요청하지 않는다)
        if m_bEnableButton:
            m_pBoard[m_eCurrentBoard].CurrentPage()
            DisableAllButton()

        m_pThis.Show( True )

        for i in range(0, eBOARD_NUMS):
            if i == m_eCurrentBoard:
                m_pBoard[i].Show( True )
            else:
                m_pBoard[i].Show( False )

        # Data Loading
        m_pStbDataLoading.Show( not m_bEnableButton )
    else:
        m_pThis.Show( False )


    return 1

#
# \brief Button이 enable 상태인지 확인
def IsEnableButton(self) -> "RwBool":
    return m_bEnableButton

#
# \brief 모든 Board를 Enable 시킨다.
def EnableAllButton(self) -> "VOID":
    # 모든 Board를 Enable TRUE
    #for( int i=0; i<eBOARD_NUMS; ++i)
    #	m_pBoard[i]->Enable( TRUE );

    m_pBoard[m_eCurrentBoard].Enable( True )

    m_pCbbTitle.Enable( True )
    m_pCbbTitle.GetButton().ClickEnable( True )

    m_pStbDataLoading.Show( False )

    m_bEnableButton = True

    GetNtlGuiManager().RemoveUpdateFunc( self )


#
# \brief 모든 Board를 Diable 시킨다.
def DisableAllButton(self) -> "VOID":
    # 모든 Board를 Enable TRUE
    # for( int i=0; i<eBOARD_NUMS; ++i)
    # m_pBoard[i]->Enable( FALSE );

    m_pBoard[m_eCurrentBoard].Enable( False )

    m_pCbbTitle.Enable( False )
    m_pCbbTitle.GetButton().ClickEnable( False )

    m_fElapsedTime = dRANKBOARD_COMMON_ENABLE_IDLE  # 3초
    m_bEnableButton = False  # 버튼 비활성화 모드

    m_pStbDataLoading.Show( True )

    #GetAlarmManager()->AlarmMessage( DST_RANKBOARD_BOARD_DATALOADING );

    GetNtlGuiManager().AddUpdateFunc( self )

def Update(self, fElapsed) -> "VOID":
    # 버튼이 비활성화 모드라면
    if m_bEnableButton == False:
        # 경과 시간을 빼주고
        m_fElapsedTime -= fElapsed

        if m_fElapsedTime < 0.0:
            # 활성화
            EnableAllButton()


#
# \brief 닫기 버튼을 클릭
def OnClickedBtnClose(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_RANKBOARD_WND_CLOSE_BTN ):
        return

    GetDialogManager().CloseDialog( DIALOG_RANKBOARD )

#
# \brief 콤보박스를 눌러서 리스트박스를 나오게 했을 때
def OnListToggledCbbTitle(self, bToggled, pComponent) -> "VOID":
    if bToggled:
        pComponent.Raise()

#
# \brief 타이틀 버튼을 클릭하였을 경우 ( 콤보박스의 Button )
def OnClickedBtnTitle(self, pComponent) -> "VOID":
    pass  # TODO(snake): port the rest of this


#
# \brief 콤보박스를 선택하였을 때 날라오는 콜백
# \param nIndex	(RwInt32) 아이템의 인덱스
def OnSelectBoard(self, nIndex) -> "VOID":
    for i in range(0, eBOARD_NUMS):
        if nIndex == i:
            m_eCurrentBoard = nIndex
            m_pBoard[i].Show(True)

            if m_bEnableButton:
                m_pBoard[i].CurrentPage()

                if m_eCurrentBoard == eBOARD_RANKBATTLE:
                    DisableAllButton()
        else:
            m_pBoard[i].Show(False)
