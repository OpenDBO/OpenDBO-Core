# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/InputActionMap.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/InputActionMap.cpp` (2551 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# precomp
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)

# core
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

CInputActionMap* CInputActionMap.m_pInstance = 0

#
# \brief Construction
def __init__(self):
    super().__init__()  # was a C++ initializer list: m_hKeyDown(0)
    ,m_hKeyUp(0)
,m_hMouseDown(0)
,m_hMouseUp(0)
,m_pCallKeyboardMove(0)
,m_pCallKeyboardDashMove(0)
,m_pCallAvatarSelect(0)
,m_pCallJump(0)
,m_pCallAirUp(0)
,m_pCallAirDown(0)
,m_pCallCharging(0)
,m_pCallBlocking(0)
,m_pCallSitAndStand(0)
,m_pCallAutoRun(0)
,m_pCallSkillQuickSlotDown(0)
,m_pCallSkillQuickSlotUp(0)
,m_pCallSkillQuickSlotExDown(0)
,m_pCallSkillQuickSlotExUp(0)
,m_pCallSkillQuickSlotEx2Down(0)
,m_pCallSkillQuickSlotEx2Up(0)
,m_pCallSkillQuickSlotChange(0)
,m_pCallExit(0)
,m_pCallLooting(0)
,m_pCallDialogAction(0)
,m_pCallTabKey(0)
,m_pCallAutoTarget(0)
,m_pCallAutoAttack(0)
,m_pCallAutoFollow(0)
,m_pCallPartySelect(0)
,m_pCallPartyAutoSelect(0)
,m_pCallScouterUse(0)
,m_pCallTargetMarking(0)
,m_pCallTargetSelecting(0)
,m_pCallChatPageChange(0)
,m_uiMoveFlags(0)
,m_bRBtnDown(0)
,m_uiServerMoveFlags(0)
,m_bActive(True)
,m_bAcceptServer(True)
    NTL_PRE(m_pInstance == 0)
    m_pInstance = self

    m_sFrontDashMap.byDown = 0
    m_sFrontDashMap.bConsumed = False
    m_sFrontDashMap.fTime = 0.0
    m_sFrontDashMap.uiMoveFlags = NTL_MOVE_F
    m_sLeftDashMap.byDown = 0
    m_sLeftDashMap.bConsumed = False
    m_sLeftDashMap.fTime = 0.0
    m_sLeftDashMap.uiMoveFlags = NTL_MOVE_L
    m_sRightDashMap.byDown = 0
    m_sRightDashMap.bConsumed = False
    m_sRightDashMap.fTime = 0.0
    m_sRightDashMap.uiMoveFlags = NTL_MOVE_R
    m_sBackDashMap.byDown = 0
    m_sBackDashMap.bConsumed = False
    m_sBackDashMap.fTime = 0.0
    m_sBackDashMap.uiMoveFlags = NTL_MOVE_B

    m_mapFlag.clear()

#
# \brief Destruction
def __del__(self):
    m_pInstance = 0
    m_mapFlag.clear()

#
# \brief CInputActionMap占쏙옙 占싸쏙옙占싹쏙옙 占쏙옙占쏙옙(占싱깍옙占쏙옙)
def GetInstance(self) -> "CInputActionMap":
    return m_pInstance

#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION("CInputActionMap::Create")

    # Link
    LinkMsg(g_EventUpdateTick, 0, SLUPDATE_PRIORITY_INPUT)
    LinkMsg(g_EventActionMapLoadInfo, 0, 0x9000)
    LinkMsg(g_EventActionMapUpdateRes, 0, 0x9000)
    LinkMsg(g_EventTLActionMapBackup, 0 )
    LinkMsg(g_EventTLActionMapRestore, 0 )

    # CallBack
    m_hKeyDown = CInputHandler.GetInstance().LinkKeyDown( self, CInputActionMap.KeyDownHandler)
    m_hKeyUp = CInputHandler.GetInstance().LinkKeyUp( self, CInputActionMap.KeyUpHandler)
    m_hMouseDown = CInputHandler.GetInstance().LinkMouseDown( self, CInputActionMap.MouseDownHandler)
    m_hMouseUp = CInputHandler.GetInstance().LinkMouseUp( self, CInputActionMap.MouseUpHandler)

    # ActionMapManager 占십깍옙화
    InitDefaultActionMap()
    m_ActionMapManager.ClearInputAction()
    m_ActionMapManager.ClearReleaseAction()
    m_ActionMapManager.ClearResult()

    RegisterFlagMap()  # 상태회복을 위한 키를 등록

    # 어플리케이션에 핫키를 등록한다. print screen/sys rq 키를 이용하기 위해
    # RegisterHotKey( CNtlApplication::GetInstance()->GetHWnd(), NTL_KEY_SNAPSHOT, 0, VK_SNAPSHOT );

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CInputActionMap::Destroy")

    # UnLink Event
    UnLinkMsg(g_EventTLActionMapBackup)
    UnLinkMsg(g_EventTLActionMapRestore)
    UnLinkMsg(g_EventActionMapUpdateRes)
    UnLinkMsg(g_EventActionMapLoadInfo)
    UnLinkMsg(g_EventUpdateTick)


    # UnLink Callback
    CInputHandler.GetInstance().UnLinkKeyDown(m_hKeyDown)
    CInputHandler.GetInstance().UnLinkKeyUp(m_hKeyUp)
    CInputHandler.GetInstance().UnLinkMouseDown(m_hMouseDown)
    CInputHandler.GetInstance().UnLinkMouseUp(m_hMouseUp)

    # UnLink
    UnLinkKeyboardMove()
    UnLinkKeyboardDashMove()
    UnLinkAvatarSelect()
    UnLinkJump()
    UnLinkAirUp()
    UnLinkAirDown()
    UnLinkCharging()
    UnLinkBlocking()
    UnLinkSitAndStand()
    UnLinkAutoRun()
    UnLinkSkillQuickSlotDown()
    UnLinkSkillQuickSlotUp()
    UnLinkSkillQuickSlotExDown()
    UnLinkSkillQuickSlotExUp()
    UnLinkSkillQuickSlotEx2Down()
    UnLinkSkillQuickSlotEx2Up()
    UnLinkSkillQuickSlotChange()
    UnLinkGameExit()
    UnLinkLooting()
    UnLinkDialogHotKey()
    UnLinkTabKey()
    UnLinkAutoTarget()
    UnLinkAutoAttack()
    UnLinkAutoFollow()
    UnLinkPartySelect()
    UnLinkPartyAutoSelect()
    UnLinkScouterUse()
    UnLinkTargetMarking()
    UnLinkTargetSelecting()
    UnLinkChatPageChane()

    NTL_RETURNVOID()

#
# \brief Update
# \param fElapsed	(RwReal) 이전 Update에서 경과된 시간
def Update(self, fElapsed) -> None:
    # InputActionMap이 비활성화 상태라면 Update하지 않는다.
    if not m_bActive:
        return

    # dash move update
    if m_sFrontDashMap.byDown > 0:
        m_sFrontDashMap.fTime += fElapsed

    if m_sLeftDashMap.byDown > 0:
        m_sLeftDashMap.fTime += fElapsed

    if m_sRightDashMap.byDown > 0:
        m_sRightDashMap.fTime += fElapsed

    if m_sBackDashMap.byDown > 0:
        m_sBackDashMap.fTime += fElapsed

    # keyboard move update
    #	if(m_uiServerMoveFlags > 0 && m_pCallKeyboardMove)
    #		m_pCallKeyboardMove->Call(m_uiServerMoveFlags);

#
# \brief HandleEvents
# \param pMsg	(RWS::CMsg&) 占싱븝옙트占쏙옙 占쌨쏙옙占쏙옙
def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobManager::HandleEvents")

    if pMsg.Id == g_EventUpdateTick:
        fElapsed = *float(pMsg.pData)
        Update(fElapsed)
    #
    elif g_EventActionMapLoadInfo == pMsg.Id:
        HandleEventActionmapLoadInfo( pMsg )
    elif g_EventActionMapUpdateRes == pMsg.Id:
        HandleEventsActionMapUpdateRes( pMsg )
    elif g_EventTLActionMapBackup == pMsg.Id:
        m_ActionMapManager.SetActionMapMode( ACTIONMAP_MODE_DEFAULT )
    elif g_EventTLActionMapRestore == pMsg.Id:
        m_ActionMapManager.SetActionMapMode( ACTIONMAP_MODE_USERSETTING )

    NTL_RETURNVOID()

#
# \brief Older clients bound ',' and '.' by character code, which are VK_SNAPSHOT and VK_DELETE.
# The print screen action took ',' away, so the server stored the pet window as unbound.
def MigrateLegacyKey(pasData, byCount, iIndex) -> "WORD":
    wAction = pasData[iIndex].wActionID
    wKey = pasData[iIndex].wKey
    wNewKey: "WORD" = None

    if wAction == ACTION_WINDOW_MASCOT and ( wKey == dNTL_KEY_EMPTY or wKey == ',' ):
        wNewKey = NTL_KEY_COMMA
    elif wAction == ACTION_WINDOW_HOIPOIMIX and ( wKey == dNTL_KEY_EMPTY or wKey == '.' ):
        wNewKey = NTL_KEY_PERIOD
    else:
        return wKey

    # keep the stored key if the player gave the new one to another action
    for i in range(0, byCount):
        if i != iIndex and pasData[i].wKey == wNewKey:
            return wKey

    return wNewKey

#
# \brief 占쏙옙占쌈울옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쌍댐옙 占쏙옙占쏙옙키 占쏙옙占쏙옙占쏙옙 占쌨는댐옙.
def HandleEventActionmapLoadInfo(self, msg) -> None:
    pPacket = msg.pData

    # pPacket->byCount가 0 이면 서버에 저장되어 있는 단축키가 없다는 것이다.
    # 클占쏙옙占싱억옙트占쏙옙 占싹듸옙 占쌘듸옙占실억옙 占쌍댐옙 占쏙옙占쏙옙키占쏙옙 占쏙옙占쏙옙占쏙옙占쌍곤옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
    if 0 == pPacket.byCount:
        m_ActionMapManager.ClearActionMap()

        # ActionMap占쏙옙 占쏙옙占실되억옙 占쌍댐옙 占썩본 占쌓션몌옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
        m_ActionMapManager.InitDefaultActionMap()

        # ��� Release Action�� ���õ� �����̳� ����� Ŭ����
        m_ActionMapManager.ClearResult()
        m_ActionMapManager.ClearReleaseAction()
        m_ActionMapManager.ClearInputAction()

        # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 占쏙옙占쏙옙
        ApplyActionMap()

        # 캡쳐( byCount 가 0 이라면 클라이언트의 단축키를 전적으로 신뢰 한다. )
        m_ActionMapManager.CaptureActionMap()
    else:
        m_ActionMapManager.ClearActionMap()

        # 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙키占쏙옙 占쌨아쇽옙 占쌓션몌옙占쏙옙 占쏙옙占쏙옙
        for i in range(0, pPacket.byCount):
            m_ActionMapManager.SetCombineKey( pPacket.asData[i].wKey, pPacket.asData[i].wActionID )

        # 캡占쏙옙(占쏙옙占쏙옙占쏙옙 占쌍댐옙 占쏙옙)
        m_ActionMapManager.CaptureActionMap()

        # ������ ����Ǿ� �ִ� ����Ʈ ������ �ʱ�ȭ
        m_ActionMapManager.InitDefaultActionMap()

        # 占쏙옙占쏙옙트 占십깍옙화 占쏙옙 占싶울옙 占쌕쏙옙 占싼뱄옙 Setting
        for i in range(0, pPacket.byCount):
            m_ActionMapManager.SetCombineKey( MigrateLegacyKey( pPacket.asData, pPacket.byCount, i ), pPacket.asData[i].wActionID )

        # ��� Release Action�� ���õ� �����̳� ����� Ŭ����
        m_ActionMapManager.ClearResult()
        m_ActionMapManager.ClearReleaseAction()
        m_ActionMapManager.ClearInputAction()

        # 占쌕쏙옙 占쏙옙占쏙옙
        ApplyActionMap()

#
# \breif 서버에 변경된 단축키 정보를 보내고 난 후의 결과
def HandleEventsActionMapUpdateRes(self, msg) -> None:
    pPacket = msg.pData

    # 占쏙옙占쏙옙
    if pPacket.bSuccess:
        # 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占실억옙占쏙옙占쏙옙 占싹븝옙占싹곤옙 占쏙옙占쏙옙占쏙옙 占싹곤옙
        # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쌍댐옙 占쏙옙占승뤄옙 占쏙옙占쏙옙占싻댐옙.
        m_ActionMapManager.CaptureActionMap()
        m_bAcceptServer = True
    # 占쏙옙占쏙옙
    else:
        # 占쏙옙占쏙옙占싹울옙占쌕몌옙 占쏙옙占쏙옙占쏙옙 캡占식듸옙 占쏙옙占쏙옙키占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙
        # 占쏙옙占쌈곤옙 占썩본 占쏙옙占쏙옙키占쏙옙 占쏙옙占쏙옙占싹울옙 占쏙옙占쏙옙占싼댐옙.

        m_ActionMapManager.InitDefaultActionMap()
        m_bAcceptServer = True

        ApplyActionMap()

#
# \brief Initializes the key information of the InputActionMap.
def Reset(self) -> None:
    # stop flying up/down when the keys are lost
    if IsDownAction(ACTION_AVATAR_JUMP) and m_pCallAirUp:
        m_pCallAirUp.Call(False)

    if IsDownAction(ACTION_AVATAR_SITDOWN) and m_pCallAirDown:
        m_pCallAirDown.Call(False)

    if m_uiServerMoveFlags != NTL_MOVE_NONE:
        if m_pCallKeyboardMove:
            m_pCallKeyboardMove.Call(NTL_MOVE_NONE)

    # If the pusher is pressed, call 0
    if IsDownAction(ACTION_AVATAR_CHARGE) and m_pCallCharging:
        m_pCallCharging.Call(0)
    SetFlagAction( ACTION_AVATAR_CHARGE, False )

    # If blocking is pressed, call 0
    if IsDownAction(ACTION_AVATAR_BLOCKING) and m_pCallBlocking:
        m_pCallBlocking.Call(0)
    SetFlagAction( ACTION_AVATAR_BLOCKING, False )

    # 占쏙옙占쏙옙占쏙옙 회占쏙옙
    for i in range(ACTION_QUICK_1, ACTION_QUICK_PLUS + 1):
        # 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍억옙占쌕몌옙(?)
        if IsDownAction( i ):
            # 0 ~ 11 ( 12占쏙옙 )
            m_pCallSkillQuickSlotUp.Call( i - ACTION_QUICK_1 )
            SetFlagAction( i, False )

    for i in range(ACTION_QUICK_1_EX, ACTION_QUICK_PLUS_EX + 1):
        if IsDownAction( i ):
            m_pCallSkillQuickSlotExUp.Call( i - ACTION_QUICK_1_EX )
            SetFlagAction( i, False )

    for i in range(ACTION_QUICK_1_EX2, ACTION_QUICK_PLUS_EX2 + 1):
        if IsDownAction( i ):
            m_pCallSkillQuickSlotEx2Up.Call( i - ACTION_QUICK_1_EX2 )
            SetFlagAction( i, False )

    m_uiKey1MoveValidFlags = 0
    m_uiKey2MoveValidFlags = 0
    m_uiMoveFlags = 0
    m_bRBtnDown = False
    m_uiServerMoveFlags = NTL_MOVE_NONE

    m_sFrontDashMap.byDown = 0
    m_sFrontDashMap.bConsumed = False
    m_sFrontDashMap.fTime = 0.0
    m_sFrontDashMap.uiMoveFlags = NTL_MOVE_F
    m_sLeftDashMap.byDown = 0
    m_sLeftDashMap.bConsumed = False
    m_sLeftDashMap.fTime = 0.0
    m_sLeftDashMap.uiMoveFlags = NTL_MOVE_L
    m_sRightDashMap.byDown = 0
    m_sRightDashMap.bConsumed = False
    m_sRightDashMap.fTime = 0.0
    m_sRightDashMap.uiMoveFlags = NTL_MOVE_R
    m_sBackDashMap.byDown = 0
    m_sBackDashMap.bConsumed = False
    m_sBackDashMap.fTime = 0.0
    m_sBackDashMap.uiMoveFlags = NTL_MOVE_B

    # ActionMap Ignore Remove
    #m_cActionMap.RemoveIgnoreKey();
    m_mapUpdownRef.clear()

    # ActionMap占쏙옙 Up Down Reference占쏙옙 클占쏙옙占쏙옙占싼댐옙.
    m_ActionMapManager.ClearInputAction()

#
# \brief 占싱듸옙占쏙옙 占쏙옙占시듸옙 占쌘료만 Reset
def ResetMoveFlags(self) -> None:
    if m_uiServerMoveFlags != NTL_MOVE_NONE:
        if m_pCallKeyboardMove:
            m_pCallKeyboardMove.Call(NTL_MOVE_NONE)

    m_uiKey1MoveValidFlags = 0
    m_uiKey2MoveValidFlags = 0
    m_uiMoveFlags = 0

    m_uiServerMoveFlags = NTL_MOVE_NONE

    m_sFrontDashMap.byDown = 0
    m_sFrontDashMap.bConsumed = False
    m_sFrontDashMap.fTime = 0.0
    m_sFrontDashMap.uiMoveFlags = NTL_MOVE_F
    m_sLeftDashMap.byDown = 0
    m_sLeftDashMap.bConsumed = False
    m_sLeftDashMap.fTime = 0.0
    m_sLeftDashMap.uiMoveFlags = NTL_MOVE_L
    m_sRightDashMap.byDown = 0
    m_sRightDashMap.bConsumed = False
    m_sRightDashMap.fTime = 0.0
    m_sRightDashMap.uiMoveFlags = NTL_MOVE_R
    m_sBackDashMap.byDown = 0
    m_sBackDashMap.bConsumed = False
    m_sBackDashMap.fTime = 0.0
    m_sBackDashMap.uiMoveFlags = NTL_MOVE_B

    # ActionMap占쏙옙 Up Down Reference占쏙옙 클占쏙옙占쏙옙占싼댐옙.
    m_ActionMapManager.ClearInputAction()

#
# \brief Key占쏙옙 Down占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싶쇽옙 占쌓쇽옙占쏙옙 찾占싣놂옙占쏙옙.
def KeyDownHandler(self, pKeyData) -> "int":
    pData = CInputHandler.GetLastKeyData()

    usAction = ACTION_INVALID

    # RepCount占쏙옙 1占싹띰옙占쏙옙 占쏙옙占쏙옙占싼다댐옙 占쏙옙占쏙옙 占싼뱄옙占쏙옙 占쏙옙占쏙옙占싼다댐옙 占쏙옙占싱댐옙.
    if pData.uiRepCount == 1:
        # TODO: The current tab key uses the hardcoded ACTION_TARGET_AUTO action ID
        # This is the code we added for tab handling in the temporary login focus window since it is mapped.
        # Create a way to work out and back out, or make sure that only tab keys are handled as exceptions.
        if False == m_bActive:
            if m_pCallTabKey and pData.uiChar == 0x09:
                m_pCallTabKey.Call()

            usPreAction = ACTION_INVALID
            usPreAction = m_ActionMapManager.InputHandlerDown( (pData.uiChar & 0xFF) )

            # if( usPreAction == ACTION_GLOBAL_SNAPSHOT )
            # {
            # GetNtlGameCameraManager()->SetCaptureScreenShot();
            # }
            # else
            if usPreAction == ACTION_CHAT_PGUP:
                if m_pCallChatPageChange:
                    m_pCallChatPageChange.Call( 0 )
            elif usPreAction == ACTION_CHAT_PGDN:
                if m_pCallChatPageChange:
                    m_pCallChatPageChange.Call( 1 )

            return 1

        nKey = pData.uiChar & 0xFF

        # KeyRef 占쏙옙占쏙옙
        KeyReference( (pData.uiChar & 0xFF) )

        # Returns if the key is ignored.
        if IsIgnoreKey((pData.uiChar & 0xFF)):
            return 1

        # Checks by sending the current key to the action map manager.
        usAction = m_ActionMapManager.InputHandlerDown( (pData.uiChar & 0xFF) )

        if usAction == ACTION_INVALID:
            return 1

        ActionDownMoveHandler( usAction )
        ActionDownDashMoveHandler( usAction )
        ActionDownBehaviorHandler( usAction )
        ActionDownGuiHandler( usAction )

    return 1

#
# \brief 키占쏙옙 Up 占실억옙占쏙옙 占쏙옙 키占쏙옙 占쏙옙占쏙옙占쏙옙 占싶쇽옙 占쌓션몌옙占쏙옙 占쏙옙占쏙옙占쏙옙 占승댐옙.
def KeyUpHandler(self, pKeyData) -> "int":
    pData = CInputHandler.GetLastKeyData()

    usAction = ACTION_INVALID

    list uiActionUpList
    if m_bActive == False:
        usPreAction = ACTION_INVALID
        usPreAction = m_ActionMapManager.InputHandlerUp( (pData.uiChar & 0xFF), uiActionUpList )

        if usPreAction == ACTION_GLOBAL_SNAPSHOT:
            GetNtlGameCameraManager().SetCaptureScreenShot()

    # VK_JUNJA는 ALT를 누른 상태에서 = 를 입력했을 경우 ( 하드코딩으로 치환해준다. )
    if (pData.uiChar & 0xFF) == VK_JUNJA:
        pData.uiChar = NTL_KEY_EQUAL

    # KeyRef 감소 : 만약 Down 되었지 않는 키라면 무조건 리턴 ( Snap Shot 만은 예외로 한다. )
    if not KeyReference( (pData.uiChar & 0xFF), False ) and ( (pData.uiChar & 0xFF) ) != VK_SNAPSHOT:
        return 1

    # Return if ignored
    if IsIgnoreKey( (pData.uiChar), True ):
        return 1

    # If you set the key, it will be parameterized as UP.
    usAction = m_ActionMapManager.InputHandlerUp( (pData.uiChar & 0xFF), uiActionUpList )

    if usAction == ACTION_INVALID:
        byErr = m_ActionMapManager.GetLastResult()

        # If there are no errors, it is the same as a normal INVALID.
        if byErr == SET_RESULT_INVALID:
            # 만약 해제해줘야 하는 Action들의 List가 있다면 모두 해제해준다.
            if not uiActionUpList.empty():
                for each( unsigned short uiActionUp in uiActionUpList )
                    ActionUpMoveHandler( uiActionUp )
                    ActionUpDashMoveHandler( uiActionUp )
                    ActionUpBehaviorHandler( uiActionUp )
                    ActionUpGuiHandler( uiActionUp )

            return 1

        # 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占실억옙占쌕몌옙 InputActionMap占쏙옙 占쏙옙占승몌옙 회占쏙옙占쏙옙占쏙옙占쌔댐옙.
        Reset()

        match byErr:
            case SET_RESULT_FIXED_KEY:
                CNtlSLEventGenerator.ActionMapClientNotify( SNtlEventActionMapClientNotify.ACTIONMAP_FIXEDKEY )
            break
            case SET_RESULT_NOT_COMBINE_ACTION:
                CNtlSLEventGenerator.ActionMapClientNotify( SNtlEventActionMapClientNotify.ACTIONMAP_NOTCOMBINE )
            break
            case SET_RESULT_ALREADY_KEY:  # 占쏙옙占쏙옙占쏙옙 占쌍댐옙 키占쏙옙 占쏙옙占쏙옙占쏙옙
                CNtlSLEventGenerator.ActionMapClientNotify( SNtlEventActionMapClientNotify.ACTIONMAP_RELEASE, m_ActionMapManager.GetLastReleaseAction() )
            break
            case SET_RESULT_SAME_KEY:
                CNtlSLEventGenerator.ActionMapClientNotify( SNtlEventActionMapClientNotify.ACTIONMAP_SAMEKEY )
            break
            case SET_RESULT_OK:
                CNtlSLEventGenerator.ActionMapClientNotify( SNtlEventActionMapClientNotify.ACTIONMAP_OK )
            break
            case _:
                break

        return 1

    ActionUpMoveHandler( usAction )
    ActionUpDashMoveHandler( usAction )
    ActionUpBehaviorHandler( usAction )
    ActionUpGuiHandler( usAction )

    return 1


def MouseDownHandler(self, pMouseData) -> "int":

    # SMouseData *pData = reinterpret_cast<SMouseData*>(pMouseData);
    #if(pData->chBtnType == MOUSE_RBTN)  //���콺 �����°� �Ŀ� ����
    #m_bRBtnDown = TRUE;

    #ConvertServerFlags(m_uiServerMoveFlags);

    return 1

def MouseUpHandler(self, pMouseData) -> "int":

    # SMouseData *pData = reinterpret_cast<SMouseData*>(pMouseData);
    #if(pData->chBtnType == MOUSE_RBTN)
    #m_bRBtnDown = FALSE;

    #ConvertServerFlags(m_uiServerMoveFlags);

    return 1

def SetActive(self, bActive) -> None:
    m_bActive = bActive

    # 비활성화라면 이동 Flag를 Reset
    if bActive == False:
        ResetMoveFlags()

def InitInputMode(self) -> None:
    m_ActionMapManager.ClearInputAction()

def GetInputMode(self) -> "RwUInt32":
    return m_ActionMapManager.GetInputAction()

def SetInputMode(self, nAction) -> None:
    if not m_ActionMapManager.SetInputAction( nAction ):
        byErr = m_ActionMapManager.GetLastResult()

        # 占쏙옙占쏙옙 占쏙옙占쏙옙
        if byErr == SET_RESULT_OK:
            return

def GetKeyName(self, nAction) -> "str":
    return m_ActionMapManager.GetKeyName( nAction )

def FindKey(self, nAction) -> "short":
    return m_ActionMapManager.FindKey( nAction )

def InitDefaultActionMap(self) -> None:
    m_ActionMapManager.InitDefaultActionMap()

#
# \brief 占쌓션몌옙占쏙옙 占쏙옙占쏙옙
#
# 자료구조인 CActionMap에서 변경된 점을 체크하고 그것을 기록하여
# 占쏙옙占쏙옙占쏙옙 占쏙옙킷占쏙옙 占쏙옙占쏙옙占싼댐옙.
def ApplyActionMap(self) -> "RwBool":
    if m_bAcceptServer == False:
        return False

    pData = [None] * NTL_SHORTCUT_MAX_COUNT  # was sSHORTCUT_UPDATE_DATA[NTL_SHORTCUT_MAX_COUNT]
    byCount = 0
    if m_ActionMapManager.GetUpdateData( pData , byCount ):
        # �ٲ� ���� �ִٸ� ��Ŷ�� ������ Result�ڵ尡 �������� ����Ǳ� ������ ������ ������ �� �� ����
        # 占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
        API_GetSLPacketGenerator().SendCharKeyUpdateReq( pData, byCount )

        m_bAcceptServer = False

        return True

    return False

def CancleActionMap(self) -> None:
    if m_bAcceptServer:
        m_ActionMapManager.RestoreActionMap()

#
# \brief ���õ� Ű�� ����Ѵ�.
# \param byKey		(RwUInt8) 키占쏙옙 VK_CODE
# \param nRefCount	(int) 占쏙옙占시듸옙 횟占쏙옙, KeyUpHandler占쏙옙占쏙옙 카占쏙옙트占쏙옙 체크占싼댐옙.
# \return 占쏙옙占쏙옙占쏙옙占쏙옙
def RegisterIgnoreKey(self, byKey, nRefCount) -> "RwBool":
    it = m_mapIgnore.find( byKey )
    # 占싱뱄옙 占쏙옙占쏙옙占쏙옙
    if it != m_mapIgnore.end():
        return False

    # 占쏙옙占쏙옙占쏙옙占쏙옙 占십는다몌옙 占쌩곤옙占싼댐옙.
    m_mapIgnore[byKey] = nRefCount

    return True

def RemoveIgnoreKey(self, byKey) -> "RwBool":
    it = m_mapIgnore.find( byKey )

    # 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
    if it == m_mapIgnore.end():
        return False

    # 占쏙옙占쏙옙占싹몌옙 占쏙옙占쏙옙
    m_mapIgnore.erase( it )

    return True

def IsIgnoreKey(self, byKey, bRef=False */) -> "RwBool":
    it = m_mapIgnore.find( byKey )

    # 占쏙옙占시되댐옙 키占쏙옙 占싣댐옙.
    if it == m_mapIgnore.end():
        return False

    # BYTE값이 INVALID라면 REF를 감소하지 않고 무시
    if it.second == 0xFF:
        return True

    # Ref Count 占쏙옙占쏙옙
    if bRef:
        (*it).second -= 1

    # 0 占쏙옙占쏙옙 占쌜거놂옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
    if (*it).second <= 0:
        m_mapIgnore.erase( it )

    # �����϶�� �˷���
    return True

def ClearIgnoreKey(self) -> None:
    m_mapIgnore.clear()

def GetActionMapMode(self) -> "RwUInt8":
    return m_ActionMapManager.GetActionMapMode()

def GetKeyDownCount(self, uiFlags) -> "RwInt32":
    iCount = 0
    for i in range(0, 4):
        if (uiFlags >> i) & 0x01:
            iCount += 1

    return iCount

def ConvertServerFlags(self, uiFlags) -> "RwUInt32":
    #The priority of the keyboard is determined.
    if uiFlags == NTL_BIT_FRONT_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_F
    elif uiFlags == NTL_BIT_TURN_LEFT_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_TURN_L
    elif uiFlags == NTL_BIT_BACK_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_B
    elif uiFlags == NTL_BIT_TURN_RIGHT_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_TURN_R
    elif uiFlags == NTL_BIT_LEFT_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_L
    elif uiFlags == NTL_BIT_RIGHT_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_R
    elif uiFlags == NTL_BIT_LF_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_F_TURN_L
    elif uiFlags == NTL_BIT_LB_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_B_TURN_L
    elif uiFlags == NTL_BIT_RF_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_F_TURN_R
    elif uiFlags == NTL_BIT_RB_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_B_TURN_R

    elif uiFlags == NTL_BIT_FL_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_F_TURN_L
    elif uiFlags == NTL_BIT_FR_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_F_TURN_R
    elif uiFlags == NTL_BIT_BL_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_B_TURN_L
    elif uiFlags == NTL_BIT_BR_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_B_TURN_R
    elif uiFlags == NTL_BIT_LL_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_L_TURN_L
    elif uiFlags == NTL_BIT_LR_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_L_TURN_R
    elif uiFlags == NTL_BIT_RL_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_R_TURN_L
    elif uiFlags == NTL_BIT_RR_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_R_TURN_R
    elif uiFlags == NTL_BIT_DOWN_MOVE:
        m_uiServerMoveFlags = NTL_MOVE_HEIGHT_DOWN

    elif uiFlags == NTL_BIT_FB_MOVE:
        ConvertServerFlags(m_uiKey1MoveValidFlags)
    else:
        m_uiServerMoveFlags = NTL_MOVE_NONE

    return m_uiServerMoveFlags

def HitTestDownDbClickDashMap(self, sDashMap, bFireOnDown=False */) -> None:
    # already fired on this press, wait for the key up
    if sDashMap.bConsumed:
        return

    if sDashMap.byDown % 2 != 0:
        return

    if sDashMap.byDown == 0:
        sDashMap.byDown += 1
    else:
        if sDashMap.fTime <= NTL_KEYBOARD_DBCLICK_TIME:
            sDashMap.byDown += 1
        else:
            sDashMap.byDown = 1

    sDashMap.fTime = 0.0

    # air forward starts on the second press, so holding the key keeps flying accelerated
    if bFireOnDown and sDashMap.byDown == 3:
        sDashMap.byDown = 0
        sDashMap.bConsumed = True

        CallDashMove(sDashMap.uiMoveFlags)


def HitTestUpDbClickDashMap(self, sDashMap) -> None:
    if sDashMap.bConsumed:
        sDashMap.bConsumed = False
        sDashMap.byDown = 0
        sDashMap.fTime = 0.0
        return

    if sDashMap.fTime <= NTL_KEYBOARD_DBCLICK_TIME:
        sDashMap.byDown += 1
    else:
        sDashMap.byDown = 0

    if sDashMap.byDown >= 4:
        CallDashMove(sDashMap.uiMoveFlags)
        sDashMap.byDown = 0

    sDashMap.fTime = 0.0

def CallDashMove(self, uiServerDashMoveFlags) -> None:
    # dash 占쏙옙占쏙옙占쏙옙(0.1 占쏙옙 占싫울옙 占쏙옙 占쌕쏙옙 占쏙옙占쏙옙占쏙옙).
    if not m_bActive or not m_pCallKeyboardDashMove:
        return

    m_pCallKeyboardDashMove.Call(uiServerDashMoveFlags)

#
# \ brief Handler according to move action
#
# When the key is pressed, the bit of the key is set to the current movement, and the
# It converts to * flag.
#
# \ param iAction (unsigned int) Action ID
def ActionDownMoveHandler(self, uiAction) -> None:
    # old server move flags
    uiOldServerMoveFlags = m_uiServerMoveFlags

    # keyboard down count check
    iKeyDownCount = GetKeyDownCount(m_uiMoveFlags)

    if iKeyDownCount == 1:
        m_uiKey1MoveValidFlags = m_uiMoveFlags

    elif iKeyDownCount == 2:
        m_uiKey2MoveValidFlags = m_uiMoveFlags

    # ACTION占쏙옙 占쏙옙占쏙옙 占썅동 占쏙옙占쏙옙
    match uiAction:
        case ACTION_AVATAR_FORWARD:
            m_uiMoveFlags |= NTL_BIT_FRONT_MOVE
        break
        case ACTION_AVATAR_BACKWARD:
            m_uiMoveFlags |= NTL_BIT_BACK_MOVE
        break
        case ACTION_AVATAR_LEFTTURN:
            m_uiMoveFlags |= NTL_BIT_TURN_LEFT_MOVE
        break
        case ACTION_AVATAR_RIGHTTURN:
            m_uiMoveFlags |= NTL_BIT_TURN_RIGHT_MOVE
        break
        case ACTION_AVATAR_LEFTSIDE:
            m_uiMoveFlags |= NTL_BIT_LEFT_MOVE
        break
        case ACTION_AVATAR_RIGHTSIDE:
            m_uiMoveFlags |= NTL_BIT_RIGHT_MOVE
        break

        case _:
            break

    # server flag convert
    if GetKeyDownCount(m_uiMoveFlags) > 2:
        ConvertServerFlags(m_uiKey2MoveValidFlags)
    else:
        ConvertServerFlags(m_uiMoveFlags)

    # If there is a change in the flag that contains the flag to move to the server
    # Send the flag.
    if m_uiServerMoveFlags != uiOldServerMoveFlags:
        if m_bActive and m_pCallKeyboardMove:
            m_pCallKeyboardMove.Call(m_uiServerMoveFlags)

#
# \brief �뽬 �̵��� üũ�Ѵ�.
#
# ���� �׼ǿ� �´� �뽬�� �ߵ��� Ȯ���Ͽ� ������ ������ �뽬�� �����Ѵ�.
# \param iAction (unsigned int)占쌓쇽옙ID
def ActionDownDashMoveHandler(self, uiAction) -> None:
    match uiAction:
        case ACTION_AVATAR_FORWARD:
            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
            HitTestDownDbClickDashMap(m_sFrontDashMap, pSobAvatar and pSobAvatar.IsAirMode())
        break
        case ACTION_AVATAR_LEFTTURN:
            case ACTION_AVATAR_LEFTSIDE:
                HitTestDownDbClickDashMap(m_sLeftDashMap)
        break
        case ACTION_AVATAR_BACKWARD:
            HitTestDownDbClickDashMap(m_sBackDashMap)
        break
        case ACTION_AVATAR_RIGHTTURN:
            case ACTION_AVATAR_RIGHTSIDE:
                HitTestDownDbClickDashMap(m_sRightDashMap)
        break
        case _:
            break

def ActionDownBehaviorHandler(self, uiAction) -> None:
    if False == m_bActive:
        return

    match uiAction:
        case ACTION_AVATAR_SITDOWN:  # sit/standup | fly down
            if m_pCallJump and IsDownAction(ACTION_AVATAR_SITDOWN) == False:
                SetFlagAction(ACTION_AVATAR_SITDOWN, True)
                m_pCallSitAndStand.Call(True)

                if m_pCallAirDown:
                    m_pCallAirDown.Call(True)
            break
        case ACTION_AVATAR_JUMP:  # jump
            if m_pCallJump and IsDownAction( ACTION_AVATAR_JUMP ) == False:
                SetFlagAction( ACTION_AVATAR_JUMP, True )

                # tw: the jump key also flies up
                if m_pCallAirUp:
                    m_pCallAirUp.Call(True)

                m_pCallJump.Call(m_uiServerMoveFlags)
            break
        case ACTION_AVATAR_LOOTING:  # 占쏙옙占쏙옙
            if m_pCallLooting:
                m_pCallLooting.Call()
            break
        case ACTION_AVATAR_CHARGE:  # 占쏙옙 占쏙옙占쏙옙占쏙옙
            if m_pCallCharging and IsDownAction( ACTION_AVATAR_CHARGE ) == False:
                SetFlagAction( ACTION_AVATAR_CHARGE, True )
                m_pCallCharging.Call( 1 )
            break
        case ACTION_AVATAR_BLOCKING:
            if m_pCallBlocking and IsDownAction( ACTION_AVATAR_BLOCKING ) == False:
                SetFlagAction( ACTION_AVATAR_BLOCKING, True )
                m_pCallBlocking.Call( 1 )
            break

#
# \brief 키占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 처占쏙옙占실댐옙 GUI 占쌓션듸옙
#
# 키占쏙옙 占쏙옙占쏙옙 占쏙옙占승울옙占쏙옙 占쌩삼옙占쏙옙 占쏙옙 占쌍댐옙 GUI占쌓션듸옙占쏙옙 占싯삼옙占싹울옙 占쏙옙占쏙옙占싹곤옙
#
# \param iAction (unsigned int)占쌓쇽옙ID
def ActionDownGuiHandler(self, uiAction) -> None:
    if False == m_bActive:
        return

    match uiAction:
        case ACTION_TARGET_SELF:  # 占쌘깍옙 占쌘쏙옙 占쏙옙占쏙옙
            if m_pCallAvatarSelect:
                m_pCallAvatarSelect.Call()
            break

        case ACTION_QUICK_1:  # 占쏙옙占쏙옙占쏙옙
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_1 ) == False:
                SetFlagAction( ACTION_QUICK_1, True )
                m_pCallSkillQuickSlotDown.Call( 0 )
            break
        case ACTION_QUICK_2:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_2 ) == False:
                SetFlagAction( ACTION_QUICK_2, True )
                m_pCallSkillQuickSlotDown.Call( 1 )
            break
        case ACTION_QUICK_3:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_3 ) == False:
                SetFlagAction( ACTION_QUICK_3, True )
                m_pCallSkillQuickSlotDown.Call( 2 )
            break
        case ACTION_QUICK_4:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_4 ) == False:
                SetFlagAction( ACTION_QUICK_4, True )
                m_pCallSkillQuickSlotDown.Call( 3 )
            break
        case ACTION_QUICK_5:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_5 ) == False:
                SetFlagAction( ACTION_QUICK_5, True )
                m_pCallSkillQuickSlotDown.Call( 4 )
            break
        case ACTION_QUICK_6:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_6 ) == False:
                SetFlagAction( ACTION_QUICK_6, True )
                m_pCallSkillQuickSlotDown.Call( 5 )
            break
        case ACTION_QUICK_7:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_7 ) == False:
                SetFlagAction( ACTION_QUICK_7, True )
                m_pCallSkillQuickSlotDown.Call( 6 )
            break
        case ACTION_QUICK_8:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_8 ) == False:
                SetFlagAction( ACTION_QUICK_8, True )
                m_pCallSkillQuickSlotDown.Call( 7 )
            break
        case ACTION_QUICK_9:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_9 ) == False:
                SetFlagAction( ACTION_QUICK_9, True )
                m_pCallSkillQuickSlotDown.Call( 8 )
            break
        case ACTION_QUICK_0:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_0 ) == False:
                SetFlagAction( ACTION_QUICK_0, True )
                m_pCallSkillQuickSlotDown.Call( 9 )
            break
        case ACTION_QUICK_MIN:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_MIN ) == False:
                SetFlagAction( ACTION_QUICK_MIN, True )
                m_pCallSkillQuickSlotDown.Call( 10 )
            break
        case ACTION_QUICK_PLUS:
            if m_pCallSkillQuickSlotDown and IsDownAction( ACTION_QUICK_MIN ) == False:
                SetFlagAction( ACTION_QUICK_PLUS, True )
                m_pCallSkillQuickSlotDown.Call( 11 )
            break

        # 확占쏙옙 1占쏙옙
        case ACTION_QUICK_1_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_1_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 0 )
            break
        case ACTION_QUICK_2_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_2_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 1 )
            break
        case ACTION_QUICK_3_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_3_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 2 )
            break
        case ACTION_QUICK_4_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_4_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 3 )
            break
        case ACTION_QUICK_5_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_5_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 4 )
            break
        case ACTION_QUICK_6_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_6_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 5 )
            break
        case ACTION_QUICK_7_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_7_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 6 )
            break
        case ACTION_QUICK_8_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_8_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 7 )
            break
        case ACTION_QUICK_9_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_9_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 8 )
            break
        case ACTION_QUICK_0_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_0_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 9 )
            break
        case ACTION_QUICK_MIN_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_MIN_EX, False )
                m_pCallSkillQuickSlotExDown.Call( 10 )
            break
        case ACTION_QUICK_PLUS_EX:
            if m_pCallSkillQuickSlotExDown:
                SetFlagAction( ACTION_QUICK_PLUS_EX, False )
                m_pCallSkillQuickSlotExDown.Call ( 11 )
            break

        # 확占쏙옙 2占쏙옙
        case ACTION_QUICK_1_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_1_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 0 )
            break
        case ACTION_QUICK_2_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_2_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 1 )
            break
        case ACTION_QUICK_3_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_3_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 2 )
            break
        case ACTION_QUICK_4_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_4_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 3 )
            break
        case ACTION_QUICK_5_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_5_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 4 )
            break
        case ACTION_QUICK_6_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_6_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 5 )
            break
        case ACTION_QUICK_7_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_7_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 6 )
            break
        case ACTION_QUICK_8_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_8_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 7 )
            break
        case ACTION_QUICK_9_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_9_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 8 )
            break
        case ACTION_QUICK_0_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_0_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 9 )
            break
        case ACTION_QUICK_MIN_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_MIN_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call( 10 )
            break
        case ACTION_QUICK_PLUS_EX2:
            if m_pCallSkillQuickSlotEx2Down:
                SetFlagAction( ACTION_QUICK_PLUS_EX2, False )
                m_pCallSkillQuickSlotEx2Down.Call ( 11 )
            break

        case ACTION_TARGET_1STPARTY:  # 첫占쏙옙째 占쏙옙티占쏙옙 占쏙옙占쏙옙
            if m_pCallPartySelect:
                m_pCallPartySelect.Call( 0 )

            break
        case ACTION_TARGET_2NDPARTY:  #  占싸뱄옙째 占쏙옙티占쏙옙 占쏙옙占쏙옙
            if m_pCallPartySelect:
                m_pCallPartySelect.Call( 1 )

            break
        case ACTION_TARGET_3RDPARTY:  # 占쏙옙占쏙옙째
            if m_pCallPartySelect:
                m_pCallPartySelect.Call( 2 )

            break
        case ACTION_TARGET_4THPARTY:  # 占쌓뱄옙째
            if m_pCallPartySelect:
                m_pCallPartySelect.Call( 3 )

            break
        case ACTION_TARGET_AUTOTARGET_PARTY:
            if m_pCallPartyAutoSelect:
                m_pCallPartyAutoSelect.Call()

            break
        case _:
            break

#
# \brief Ű���� ���� �̵��׼� �ڵ鷯
#
# 키 占쏙옙占쏙옙 占쏙옙占쏙옙 占쌩삼옙占싹댐옙 占싱듸옙 占쌓쇽옙占쏙옙 처占쏙옙占싼댐옙.
#
# \param iAction (unsigned int)占쌓쇽옙ID
def ActionUpMoveHandler(self, uiAction) -> None:
    match uiAction:
        case ACTION_AVATAR_FORWARD:  # 占쏙옙占쏙옙
            m_uiMoveFlags &= (~NTL_BIT_FRONT_MOVE)

            if GetKeyDownCount(m_uiMoveFlags) > 2:
                ConvertServerFlags(m_uiKey2MoveValidFlags)
            else:
                ConvertServerFlags(m_uiMoveFlags)

            if m_bActive and m_pCallKeyboardMove:
                m_pCallKeyboardMove.Call(m_uiServerMoveFlags)

            break
        case ACTION_AVATAR_LEFTTURN:  # 占쏙옙회占쏙옙
            m_uiMoveFlags &= (~NTL_BIT_TURN_LEFT_MOVE)

            if GetKeyDownCount(m_uiMoveFlags) > 2:
                ConvertServerFlags(m_uiKey2MoveValidFlags)
            else:
                ConvertServerFlags(m_uiMoveFlags)

            if m_bActive and m_pCallKeyboardMove:
                m_pCallKeyboardMove.Call(m_uiServerMoveFlags)

            break
        case ACTION_AVATAR_BACKWARD:  # 占쏙옙占쏙옙
            m_uiMoveFlags &= (~NTL_BIT_BACK_MOVE)

            if GetKeyDownCount(m_uiMoveFlags) > 2:
                ConvertServerFlags(m_uiKey2MoveValidFlags)
            else:
                ConvertServerFlags(m_uiMoveFlags)

            if m_bActive and m_pCallKeyboardMove:
                m_pCallKeyboardMove.Call(m_uiServerMoveFlags)
        break
        case ACTION_AVATAR_RIGHTTURN:  # 占쏙옙회占쏙옙
            m_uiMoveFlags &= (~NTL_BIT_TURN_RIGHT_MOVE)

            if GetKeyDownCount(m_uiMoveFlags) > 2:
                ConvertServerFlags(m_uiKey2MoveValidFlags)
            else:
                ConvertServerFlags(m_uiMoveFlags)

            if m_bActive and m_pCallKeyboardMove:
                m_pCallKeyboardMove.Call(m_uiServerMoveFlags)
        break
        case ACTION_AVATAR_LEFTSIDE:
            m_uiMoveFlags &= (~NTL_BIT_LEFT_MOVE)

            if GetKeyDownCount(m_uiMoveFlags) > 2:
                ConvertServerFlags(m_uiKey2MoveValidFlags)
            else:
                ConvertServerFlags(m_uiMoveFlags)

            if m_bActive and m_pCallKeyboardMove:
                m_pCallKeyboardMove.Call(m_uiServerMoveFlags)
        break
        case ACTION_AVATAR_RIGHTSIDE:
            m_uiMoveFlags &= (~NTL_BIT_RIGHT_MOVE)

            if GetKeyDownCount(m_uiMoveFlags) > 2:
                ConvertServerFlags(m_uiKey2MoveValidFlags)
            else:
                ConvertServerFlags(m_uiMoveFlags)

            if m_bActive and m_pCallKeyboardMove:
                m_pCallKeyboardMove.Call(m_uiServerMoveFlags)
        break

        case _:
            break

#
# \brief Ű���� ���� �̵� �׼��� �뽬 �ڵ鷯
#
# Ű���� ���� �̵� �׼ǿ� �뽬�� ó���ؾ� �ϴ� �κ����� Ȯ���ϰ� �����Ѵ�.
#
# \param iAction (unsigned int)占쌓쇽옙ID
def ActionUpDashMoveHandler(self, uiAction) -> None:
    match uiAction:
        case ACTION_AVATAR_FORWARD:
            HitTestUpDbClickDashMap(m_sFrontDashMap)
        break
        case ACTION_AVATAR_LEFTTURN:
            case ACTION_AVATAR_LEFTSIDE:
                HitTestUpDbClickDashMap(m_sLeftDashMap)
        break
        case ACTION_AVATAR_BACKWARD:
            HitTestUpDbClickDashMap(m_sBackDashMap)
        break
        case ACTION_AVATAR_RIGHTTURN:
            case ACTION_AVATAR_RIGHTSIDE:
                HitTestUpDbClickDashMap(m_sRightDashMap)
        break
        case _:
            break

def ActionUpBehaviorHandler(self, uiAction) -> None:
    if False == m_bActive:
        return

    match uiAction:
        case ACTION_AVATAR_SITDOWN:
            if m_pCallSitAndStand:
                SetFlagAction(ACTION_AVATAR_SITDOWN, False)
                m_pCallSitAndStand.Call(False)

            if m_pCallAirDown:
                m_pCallAirDown.Call(False)
        break
        case ACTION_AVATAR_AUTORUN:
            if m_pCallAutoRun:
                m_pCallAutoRun.Call()

            break
        case ACTION_TARGET_AUTO:  # 가까운 적 선택
            if m_pCallAutoTarget:
                m_pCallAutoTarget.Call()
            break
        case ACTION_TARGET_AUTOATK:  # 占쌘듸옙 占쏙옙占쏙옙
            if m_pCallAutoAttack:
                m_pCallAutoAttack.Call()
            break
        case ACTION_TARGET_AUTOFOLLOW:
            if m_pCallAutoFollow:
                m_pCallAutoFollow.Call()
            break
        case ACTION_AVATAR_CHARGE:
            if m_pCallCharging:
                SetFlagAction( ACTION_AVATAR_CHARGE, False )
                m_pCallCharging.Call(0)
            break
        case ACTION_AVATAR_JUMP:  # 占쏙옙占쏙옙 Flag 회占쏙옙
            if m_pCallJump:
                SetFlagAction( ACTION_AVATAR_JUMP, False )
                m_pCallJump.Call(NTL_MOVE_UNKNOWN)

            if m_pCallAirUp:
                m_pCallAirUp.Call(False)

        break
        case ACTION_AVATAR_BLOCKING:
            if m_pCallBlocking:
                SetFlagAction( ACTION_AVATAR_BLOCKING, False )
                m_pCallBlocking.Call(0)
            break
        case ACTION_AVATAR_SCOUTER:
            if m_pCallScouterUse:
                m_pCallScouterUse.Call()
            break
        case ACTION_TARGET_MARKING_1:
            if m_pCallTargetMarking:
                m_pCallTargetMarking.Call(0)
            break
        case ACTION_TARGET_MARKING_2:
            if m_pCallTargetMarking:
                m_pCallTargetMarking.Call(1)
            break
        case ACTION_TARGET_MARKING_3:
            if m_pCallTargetMarking:
                m_pCallTargetMarking.Call(2)
            break
        case ACTION_TARGET_MARKING_4:
            if m_pCallTargetMarking:
                m_pCallTargetMarking.Call(3)
            break
        case ACTION_TARGET_MARKING_5:
            if m_pCallTargetMarking:
                m_pCallTargetMarking.Call(4)
            break
        case ACTION_TARGET_SELECTING_1:
            if m_pCallTargetSelecting:
                m_pCallTargetSelecting.Call(0)
            break
        case ACTION_TARGET_SELECTING_2:
            if m_pCallTargetSelecting:
                m_pCallTargetSelecting.Call(1)
            break
        case ACTION_TARGET_SELECTING_3:
            if m_pCallTargetSelecting:
                m_pCallTargetSelecting.Call(2)
            break
        case ACTION_TARGET_SELECTING_4:
            if m_pCallTargetSelecting:
                m_pCallTargetSelecting.Call(3)
            break
        case ACTION_TARGET_SELECTING_5:
            if m_pCallTargetSelecting:
                m_pCallTargetSelecting.Call(4)
            break
        case _:
            break

#
# \brief Ű���� ���� GUI �׼��� �ڵ鷯
#
# \param iAction (unsigned int)占쌓쇽옙ID
def ActionUpGuiHandler(self, uiAction) -> None:
    if False == m_bActive:
        return

    match uiAction:
        case ACTION_GLOBAL_CANCLE:
            if m_pCallExit:
                m_pCallExit.Call()
            break
        case ACTION_QUICK_1:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_1, False )
                m_pCallSkillQuickSlotUp.Call( 0 )
            break
        case ACTION_QUICK_2:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_2, False )
                m_pCallSkillQuickSlotUp.Call( 1 )
            break
        case ACTION_QUICK_3:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_3, False )
                m_pCallSkillQuickSlotUp.Call( 2 )
            break
        case ACTION_QUICK_4:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_4, False )
                m_pCallSkillQuickSlotUp.Call( 3 )
            break
        case ACTION_QUICK_5:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_5, False )
                m_pCallSkillQuickSlotUp.Call( 4 )
            break
        case ACTION_QUICK_6:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_6, False )
                m_pCallSkillQuickSlotUp.Call( 5 )
            break
        case ACTION_QUICK_7:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_7, False )
                m_pCallSkillQuickSlotUp.Call( 6 )
            break
        case ACTION_QUICK_8:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_8, False )
                m_pCallSkillQuickSlotUp.Call( 7 )
            break
        case ACTION_QUICK_9:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_9, False )
                m_pCallSkillQuickSlotUp.Call( 8 )
            break
        case ACTION_QUICK_0:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_0, False )
                m_pCallSkillQuickSlotUp.Call( 9 )
            break
        case ACTION_QUICK_MIN:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_MIN, False )
                m_pCallSkillQuickSlotUp.Call( 10 )
            break
        case ACTION_QUICK_PLUS:
            if m_pCallSkillQuickSlotUp:
                SetFlagAction( ACTION_QUICK_PLUS, False )
                m_pCallSkillQuickSlotUp.Call ( 11 )
            break

        # 확占쏙옙 1占쏙옙
        case ACTION_QUICK_1_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_1_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 0 )
            break
        case ACTION_QUICK_2_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_2_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 1 )
            break
        case ACTION_QUICK_3_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_3_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 2 )
            break
        case ACTION_QUICK_4_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_4_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 3 )
            break
        case ACTION_QUICK_5_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_5_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 4 )
            break
        case ACTION_QUICK_6_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_6_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 5 )
            break
        case ACTION_QUICK_7_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_7_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 6 )
            break
        case ACTION_QUICK_8_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_8_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 7 )
            break
        case ACTION_QUICK_9_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_9_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 8 )
            break
        case ACTION_QUICK_0_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_0_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 9 )
            break
        case ACTION_QUICK_MIN_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_MIN_EX, False )
                m_pCallSkillQuickSlotExUp.Call( 10 )
            break
        case ACTION_QUICK_PLUS_EX:
            if m_pCallSkillQuickSlotExUp:
                SetFlagAction( ACTION_QUICK_PLUS_EX, False )
                m_pCallSkillQuickSlotExUp.Call ( 11 )
            break

        # 확占쏙옙 2占쏙옙
        case ACTION_QUICK_1_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_1_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 0 )
            break
        case ACTION_QUICK_2_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_2_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 1 )
            break
        case ACTION_QUICK_3_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_3_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 2 )
            break
        case ACTION_QUICK_4_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_4_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 3 )
            break
        case ACTION_QUICK_5_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_5_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 4 )
            break
        case ACTION_QUICK_6_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_6_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 5 )
            break
        case ACTION_QUICK_7_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_7_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 6 )
            break
        case ACTION_QUICK_8_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_8_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 7 )
            break
        case ACTION_QUICK_9_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_9_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 8 )
            break
        case ACTION_QUICK_0_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_0_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 9 )
            break
        case ACTION_QUICK_MIN_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_MIN_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call( 10 )
            break
        case ACTION_QUICK_PLUS_EX2:
            if m_pCallSkillQuickSlotEx2Up:
                SetFlagAction( ACTION_QUICK_PLUS_EX2, False )
                m_pCallSkillQuickSlotEx2Up.Call ( 11 )
            break

        case ACTION_QUICK_PREV:
            if m_pCallSkillQuickSlotChange:
                m_pCallSkillQuickSlotChange.Call( 0 )
            break
        case ACTION_QUICK_NEXT:
            if m_pCallSkillQuickSlotChange:
                m_pCallSkillQuickSlotChange.Call( 1 )
            break
        case ACTION_CHAT_PGUP:
            if m_pCallChatPageChange:
                m_pCallChatPageChange.Call( 0 )
        break
        case ACTION_CHAT_PGDN:
            if m_pCallChatPageChange:
                m_pCallChatPageChange.Call( 1 )
        break
        case ACTION_GLOBAL_SNAPSHOT:  # 스크린 캡쳐 기능
            GetNtlGameCameraManager().SetCaptureScreenShot()
            break
        case _:
            break

    # ���̾�α� �׼� ó��
    if m_pCallDialogAction:
        m_pCallDialogAction.Call( uiAction )

#
# \brief Register actions that require state recovery.
def RegisterFlagMap(self) -> None:
    m_mapFlag[ACTION_AVATAR_CHARGE] = False  # 占쏙옙 占쏙옙占쏙옙占쏙옙
    m_mapFlag[ACTION_AVATAR_BLOCKING] = False  # 占쏙옙占쏙옙킹
    m_mapFlag[ACTION_AVATAR_SITDOWN] = False  # sit/stand up & fly down
    m_mapFlag[ACTION_AVATAR_JUMP] = False  # 占쏙옙占쏙옙
    m_mapFlag[ACTION_QUICK_1] = False  # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙키占쏙옙
    m_mapFlag[ACTION_QUICK_2] = False
    m_mapFlag[ACTION_QUICK_3] = False
    m_mapFlag[ACTION_QUICK_4] = False
    m_mapFlag[ACTION_QUICK_5] = False
    m_mapFlag[ACTION_QUICK_6] = False
    m_mapFlag[ACTION_QUICK_7] = False
    m_mapFlag[ACTION_QUICK_8] = False
    m_mapFlag[ACTION_QUICK_9] = False
    m_mapFlag[ACTION_QUICK_0] = False
    m_mapFlag[ACTION_QUICK_MIN] = False
    m_mapFlag[ACTION_QUICK_PLUS] = False
    m_mapFlag[ACTION_QUICK_1_EX] = False
    m_mapFlag[ACTION_QUICK_2_EX] = False
    m_mapFlag[ACTION_QUICK_3_EX] = False
    m_mapFlag[ACTION_QUICK_4_EX] = False
    m_mapFlag[ACTION_QUICK_5_EX] = False
    m_mapFlag[ACTION_QUICK_6_EX] = False
    m_mapFlag[ACTION_QUICK_7_EX] = False
    m_mapFlag[ACTION_QUICK_8_EX] = False
    m_mapFlag[ACTION_QUICK_9_EX] = False
    m_mapFlag[ACTION_QUICK_0_EX] = False
    m_mapFlag[ACTION_QUICK_MIN_EX] = False
    m_mapFlag[ACTION_QUICK_PLUS_EX] = False
    m_mapFlag[ACTION_QUICK_1_EX2] = False
    m_mapFlag[ACTION_QUICK_2_EX2] = False
    m_mapFlag[ACTION_QUICK_3_EX2] = False
    m_mapFlag[ACTION_QUICK_4_EX2] = False
    m_mapFlag[ACTION_QUICK_5_EX2] = False
    m_mapFlag[ACTION_QUICK_6_EX2] = False
    m_mapFlag[ACTION_QUICK_7_EX2] = False
    m_mapFlag[ACTION_QUICK_8_EX2] = False
    m_mapFlag[ACTION_QUICK_9_EX2] = False
    m_mapFlag[ACTION_QUICK_0_EX2] = False
    m_mapFlag[ACTION_QUICK_MIN_EX2] = False
    m_mapFlag[ACTION_QUICK_PLUS_EX2] = False

#
# \brief 占쏙옙占쏙옙 占쌓쇽옙占쏙옙 占쏙옙占승몌옙 占쏙옙占쏙옙占쏙옙 占승댐옙.
# \param iAction	占쌓쇽옙
# \return 占쌓쇽옙占쏙옙 占쏙옙占쏙옙 ( 占쏙옙占쏙옙占쏙옙 FALSE )
def IsDownAction(self, uiAction) -> "RwBool":
    it = m_mapFlag.find( uiAction )
    if it == m_mapFlag.end():
        return False

    return (*it).second

#
# \brief 占쌓쇽옙占쏙옙 占시뤄옙占쌓몌옙 占쏙옙占쏙옙占싼댐옙.
# \param iAction	占쌓쇽옙占쏙옙 NUMBER
# \param bDown		占쌕울옙占쏙옙 占쏙옙占쏙옙
# \return 占쏙옙占쏙옙占쏙옙占쏙옙
def SetFlagAction(self, uiAction, bDown) -> "RwBool":
    it = m_mapFlag.find( uiAction )
    if it == m_mapFlag.end():
        return False

    (*it).second = bDown
    return True

def UnLinkKeyboardMove(self) -> None:
    if m_pCallKeyboardMove:
        NTL_DELETE(m_pCallKeyboardMove)

def UnLinkKeyboardDashMove(self) -> None:
    if m_pCallKeyboardDashMove:
        NTL_DELETE(m_pCallKeyboardDashMove)

def UnLinkAvatarSelect(self) -> None:
    if m_pCallAvatarSelect:
        NTL_DELETE(m_pCallAvatarSelect)

def UnLinkJump(self) -> None:
    if m_pCallJump:
        NTL_DELETE(m_pCallJump)

def UnLinkAirUp(self) -> None:
    if m_pCallAirUp:
        NTL_DELETE(m_pCallAirUp)

def UnLinkAirDown(self) -> None:
    if m_pCallAirDown:
        NTL_DELETE(m_pCallAirDown)

def UnLinkCharging(self) -> None:
    if m_pCallCharging:
        NTL_DELETE(m_pCallCharging)

def UnLinkBlocking(self) -> None:
    if m_pCallBlocking:
        NTL_DELETE(m_pCallBlocking)

def UnLinkSitAndStand(self) -> None:
    if m_pCallSitAndStand:
        NTL_DELETE(m_pCallSitAndStand)

def UnLinkAutoRun(self) -> None:
    if m_pCallAutoRun:
        NTL_DELETE(m_pCallAutoRun)

def UnLinkSkillQuickSlotDown(self) -> None:
    if m_pCallSkillQuickSlotDown:
        NTL_DELETE(m_pCallSkillQuickSlotDown)

def UnLinkSkillQuickSlotUp(self) -> None:
    if m_pCallSkillQuickSlotUp:
        NTL_DELETE(m_pCallSkillQuickSlotUp)

def UnLinkSkillQuickSlotExDown(self) -> None:
    if m_pCallSkillQuickSlotExDown:
        NTL_DELETE(m_pCallSkillQuickSlotExDown)

def UnLinkSkillQuickSlotExUp(self) -> None:
    if m_pCallSkillQuickSlotExUp:
        NTL_DELETE(m_pCallSkillQuickSlotExUp)

def UnLinkSkillQuickSlotEx2Down(self) -> None:
    if m_pCallSkillQuickSlotEx2Down:
        NTL_DELETE(m_pCallSkillQuickSlotEx2Down)

def UnLinkSkillQuickSlotEx2Up(self) -> None:
    if m_pCallSkillQuickSlotEx2Up:
        NTL_DELETE(m_pCallSkillQuickSlotEx2Up)

def UnLinkSkillQuickSlotChange(self) -> None:
    if m_pCallSkillQuickSlotChange:
        NTL_DELETE(m_pCallSkillQuickSlotChange)

def UnLinkGameExit(self) -> None:
    if m_pCallExit:
        NTL_DELETE(m_pCallExit)

def UnLinkLooting(self) -> None:
    if m_pCallLooting:
        NTL_DELETE(m_pCallLooting)

def UnLinkDialogHotKey(self) -> None:
    if m_pCallDialogAction:
        NTL_DELETE(m_pCallDialogAction)

def UnLinkTabKey(self) -> None:
    if m_pCallTabKey:
        NTL_DELETE(m_pCallTabKey)

def UnLinkAutoTarget(self) -> None:
    if m_pCallAutoTarget:
        NTL_DELETE(m_pCallAutoTarget)

def UnLinkAutoAttack(self) -> None:
    if m_pCallAutoAttack:
        NTL_DELETE(m_pCallAutoAttack)

def UnLinkAutoFollow(self) -> None:
    if m_pCallAutoFollow:
        NTL_DELETE(m_pCallAutoFollow)

def UnLinkPartySelect(self) -> None:
    if m_pCallPartySelect:
        NTL_DELETE(m_pCallPartySelect)

def UnLinkPartyAutoSelect(self) -> None:
    if m_pCallPartyAutoSelect:
        NTL_DELETE(m_pCallPartyAutoSelect)

def UnLinkScouterUse(self) -> None:
    if m_pCallScouterUse:
        NTL_DELETE(m_pCallScouterUse)

def UnLinkTargetMarking(self) -> None:
    if m_pCallTargetMarking:
        NTL_DELETE(m_pCallTargetMarking)

def UnLinkTargetSelecting(self) -> None:
    if m_pCallTargetSelecting:
        NTL_DELETE(m_pCallTargetSelecting)

def UnLinkChatPageChane(self) -> None:
    if m_pCallChatPageChange:
        NTL_DELETE(m_pCallChatPageChange)

#
# \brief 키의 Up/Down 횟수를 기록한다.
# \param byChar		(RwUInt8) 키占쏙옙 占쏙옙占쏙옙占쏙옙
# \param bDown		(RwBool) 키占쏙옙 Up/Down 占쏙옙占쏙옙
# \return 키가 이미 맵에 존재해서 Ref 증/감이 일어났을 경우 TRUE
def KeyReference(self, byChar, bDown=True */) -> "RwBool":
    # �̹� Ű�� ������ ���
    it = m_mapUpdownRef.find( byChar )
    if it != m_mapUpdownRef.end():
        # Ref 占쏙옙占쏙옙
        if bDown:
            (*it).second += 1
        else:
            # Ref 占쏙옙占쏙옙
            (*it).second -= 1
            if (*it).second <= 0:
                m_mapUpdownRef.erase( it )

        return True
    # Ű�� �������� ���� ���
    else:
        if bDown:
            m_mapUpdownRef[byChar] = 1

        return False
