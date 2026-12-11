# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboEventGenerator.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboEventGenerator.cpp` (1982 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from ScriptLinkTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


def LogInServerConnect(self, byConnectType) -> None:
    sConnect: "SDboEventServerConnect" = None
    sConnect.byConnectType = byConnectType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLogInServerConnect
    msg.pData = void(sConnect)
    PostMsg(msg, void(sConnect), len(SDboEventServerConnect))

def LobbyServerConnect(self, byConnectType) -> None:
    sConnect: "SDboEventServerConnect" = None
    sConnect.byConnectType = byConnectType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLobbyServerConnect
    msg.pData = void(sConnect)
    PostMsg(msg, void(sConnect), len(SDboEventServerConnect))

def GameServerConnect(self, byConnectType) -> None:
    sConnect: "SDboEventServerConnect" = None
    sConnect.byConnectType = byConnectType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGameServerConnect
    msg.pData = void(sConnect)

    PostMsg(msg, void(sConnect), len(SDboEventServerConnect))

def StageCreate(self, pStageName) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventCreateStage

    data: "SNtlEventStageData" = None
    strcpy_s(data.chStageName, 128, pStageName)

    PostMsg(msg, void(data), len(SNtlEventStageData))

def StageDelete(self, pStageName) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventDeleteStage

    data: "SNtlEventStageData" = None
    strcpy_s(data.chStageName, 128, pStageName)

    PostMsg(msg, void(data), len(SNtlEventStageData))

def Debug_for_Developer(self, uiType) -> None:
    sDeveloperData: "sDboDeveloperData" = None
    sDeveloperData.uiType = uiType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventDebug_for_Developer
    msg.pData = void(sDeveloperData)

    PostMsg(msg, void(sDeveloperData), len(sDboDeveloperData))

def LobbyPacketHelper(self, uiCord) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventLobbyPacketHelper
    msg.pData = void(uiCord)
    _SendMsg(msg)

def LogInStageStateEnter(self, byState) -> None:
    sStageEnter: "SDboEventLogInStageStateEnter" = None
    sStageEnter.byState = byState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLogInStageStateEnter
    msg.pData = void(sStageEnter)
    _SendMsg(msg)

def LogInStageStateExit(self, byState) -> None:
    sStageExit: "SDboEventLogInStageStateExit" = None
    sStageExit.byState = byState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLogInStageStateExit
    msg.pData = void(sStageExit)
    _SendMsg(msg)

def LogInStageTimeOut(self, byState) -> None:
    sStageTimeOut: "SDboEventLogInStageTimeOut" = None
    sStageTimeOut.byState = byState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLogInStageTimeOut
    msg.pData = void(sStageTimeOut)
    _SendMsg(msg)

def CharStageStateEnter(self, byState) -> None:
    sStageEnter: "SDboEventCharStageStateEnter" = None
    sStageEnter.byState = byState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCharStageStateEnter
    msg.pData = void(sStageEnter)
    _SendMsg(msg)

def CharStageStateExit(self, byState) -> None:
    sStageExit: "SDboEventCharStageStateExit" = None
    sStageExit.byState = byState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCharStageStateExit
    msg.pData = void(sStageExit)
    _SendMsg(msg)

def CharMaking(self, bSetDefaultCamera, byRace, byClass, byHair, byHairColor, byFace, bySkinColor, byGender) -> None:
    sCharMake: "SNtlEventCharMake" = None
    sCharMake.bSetDefaultCamera = bSetDefaultCamera
    sCharMake.byRace = byRace
    sCharMake.byClass = byClass
    sCharMake.byHair = byHair
    sCharMake.bySkinColor = bySkinColor
    sCharMake.byFace = byFace
    sCharMake.byHairColor = byHairColor
    sCharMake.byGender = byGender

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCharMake
    msg.pData = void(sCharMake)
    _SendMsg(msg)

def LoginEvent(self, byMessage, isButton=False */, fValue=0. */, uiExData=0 */) -> None:
    sLoginMessage: "SDboEventLoginMessage" = None

    sLoginMessage.byMessage = byMessage
    sLoginMessage.fValue = fValue
    sLoginMessage.uiExData = uiExData
    sLoginMessage.isButton = isButton

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLoginMessage
    msg.pData = void(sLoginMessage)
    _SendMsg(msg)

def LoginPostEvent(self, byMessage, fValue=0. */, uiExData=0 */) -> None:
    sLoginMessage: "SDboEventLoginMessage" = None

    sLoginMessage.byMessage = byMessage
    sLoginMessage.fValue = fValue
    sLoginMessage.uiExData = uiExData
    sLoginMessage.isButton = False

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLoginMessage
    msg.pData = void(sLoginMessage)

    PostMsg(msg, void(sLoginMessage), len(SDboEventLoginMessage))


def LobbyEvent(self, byMessage, fValue=0. */, uiExData=0 */) -> None:
    sLobbyMessage: "SDboEventLobbyMessage" = None

    sLobbyMessage.byMessage = byMessage
    sLobbyMessage.fValue = fValue
    sLobbyMessage.uiExData = uiExData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventLobbyMessage
    msg.pData = void(sLobbyMessage)
    _SendMsg(msg)

def LoginGuiEnable(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventLoginGuiEnable

    _SendMsg(msg)

def LoginSuccess(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventLoginSuccess

    _SendMsg(msg)

def SendVirtualKeyboard(self, key) -> None:
    sData: "SDboEventKeyboard" = None
    sData.key = key
    SEND_MSG(g_EventVirtualKeyboard, sData)

def CharSelectGuiEnable(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventCharSelectGuiEnable

    _SendMsg(msg)

def MsgBoxShow(self, strKey, pString, bPopup=False */, bHasInput=False*/, fShowTime=0.0 */, pData=None */, plistCustomBtn=None */, bAcceptDuplicate=True */, bUpdate=False */) -> None:
    data: "SDboEventMsgBoxShow" = None

    if pString:
        data.wstrString = pString

    data.strKey = strKey
    data.bPopup = bPopup
    data.fShowTime = fShowTime
    data.bHasInput = bHasInput
    data.pData = pData
    data.plistCustomBtn = plistCustomBtn
    data.bAcceptDuplicate = bAcceptDuplicate
    data.bUpdate = bUpdate

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMsgBoxShow
    msg.pData = void(data)

    _SendMsg(msg)

def MsgBoxResult(self, eResult, StringID, pData) -> None:
    data: "SDboEventMsgBoxResult" = None
    data.eResult = eResult
    data.strID = StringID
    data.pData = None

    if pData:
        data.pData = pData

    SEND_MSG(g_EventMsgBoxResult, data)

def ChatGuiMode(self, bMode) -> None:
    data: "SDboEventChatGuiMode" = None
    data.bMode = bMode

    msg: "RWS.CMsg" = None
    msg.Id = g_EventChatGuiMode
    msg.pData = void(data)

    _SendMsg(msg)

def SayMessage(self, byMsgType, pUserName, wMsgLen, pMessage, hObject=INVALID_SERIAL_ID */, byChannel=0xff*/) -> None:
    data: "SDboEventSayMessage" = None
    memset(data, 0, len(data))
    data.byMsgType = byMsgType
    data.uiSerial = hObject

    if pUserName:
        NTL_SAFE_WCSCPY(data.wchUserName, pUserName)

    if pMessage:
        NTL_SAFE_WCSCPY(data.wchMessage, pMessage)

    data.byChannel = byChannel

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSayMessage
    msg.pData = void(data)

    _SendMsg(msg)

def SetTextToInputChat(self, pString) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventSetTextToChatInput
    msg.pData = void(pString)

    _SendMsg(msg)

def TimeFixedNotifyMessage(self, bActive, strStringID, pString) -> None:
    data: "SDboEventTimeFixedNotify" = None
    memset(data, 0, len(data))
    data.bActive = bActive
    data.strStringID = strStringID
    data.pString = pString

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTimeFixedNotify
    msg.pData = void(data)

    _SendMsg(msg)

def CautionSideNotify(self, bActive, strStringID, pString, fLifeTime) -> None:
    data: "SDboEventCautionSideNotify" = None
    data.bActive = bActive
    data.strStringID = strStringID
    data.pString = pString
    data.fLifeTime = fLifeTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCautionSideNotify
    msg.pData = void(data)

    _SendMsg(msg)

def NotifyMessage(self, eType, pMessage) -> None:
    data: "SDboEventNotify" = None
    memset( data, 0, len( data ) )
    data.eType = eType
    NTL_SAFE_WCSCPY(data.wchMessage, pMessage)
    #memcpy( data.wchMessage, pMessage, sizeof( WCHAR ) * NTL_MAX_LENGTH_OF_CHAT_MESSAGE);

    SEND_MSG(g_EventNotify, data)

def FlashNotify(self, byProgressType=0xff */, byMessageValue=0xff */, byMessageType=0xff */) -> None:
    data: "SDboEventFlashNotify" = None
    data.byProgressType = byProgressType
    data.byMessageValue = byMessageValue
    data.byMessageType = byMessageType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventFlashNotify
    msg.pData = void( data )

    _SendMsg( msg )

def GroupNotify(self, byType, pwcText) -> None:
    data: "SDboEventGroupNotify" = None
    data.byType = byType
    data.pwcText = pwcText

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGroupNotify
    msg.pData = void( data )

    _SendMsg( msg )

def NameNotify(self, pwcText) -> None:
    data: "SDboEventNameNotify" = None
    data.pwcText = pwcText

    msg: "RWS.CMsg" = None
    msg.Id = g_EventNameNotify
    msg.pData = void( data )

    _SendMsg( msg )

def FlashNotifyString(self, pcFlashFile, pcSecondFlashFile=None */, bFinshNotify=True */) -> None:
    data: "SDboEventFlashNotifyString" = None
    data.pcFlashFile = pcFlashFile
    data.pcSecondFlashFile = pcSecondFlashFile
    data.bFinishNotify = bFinshNotify

    msg: "RWS.CMsg" = None
    msg.Id = g_EventFlashNotifyString
    msg.pData = void( data )

    _SendMsg( msg )

def FlashFinishNotify(self, byProgressType=0xff */, byMessageValue=0xff */, byMessageType=0xff */, pcText=None */, pcText2=None */) -> None:
    data: "SDboEventFlashFinishNotify" = None
    data.byProgressType = byProgressType
    data.byMessageValue = byMessageValue
    data.byMessageType = byMessageType
    data.pcFlashFile = pcText
    data.pcSecondFlashFile = pcText2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventFlashFinishNotify
    msg.pData = void( data )

    _SendMsg( msg )

def IconMoveClick(self, bPickUp) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventIconMoveClick
    msg.pData = bPickUp

    _SendMsg(msg)

def IconPopupShow(self, bShow, uiSerial, nSrcPlace, nSrcSlotIdx=0 */, nXPos=0 */, nYPos=0 */) -> None:
    data: "SDboEventIconPopupShow" = None
    memset(data, 0, len(data))
    data.bShow = bShow
    data.uiSerial = uiSerial
    data.nSrcSlotIdx = nSrcSlotIdx
    data.nXPos = nXPos
    data.nYPos = nYPos
    data.nSrcPlace = nSrcPlace

    msg: "RWS.CMsg" = None
    msg.Id = g_EventIconPopupShow
    msg.pData = void( data )

    _SendMsg(msg)

def IconPopupResult(self, uiSerial, nSrcPlace, nSrcSlotIdx, nWorkId) -> None:
    data: "SDboEventIconPopupResult" = None
    memset(data, 0, len(data))
    data.uiSerial = uiSerial
    data.nSrcPlace = nSrcPlace
    data.nSrcSlotIdx = nSrcSlotIdx
    data.nWorkId = nWorkId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventIconPopupResult
    msg.pData = void( data )

    _SendMsg(msg)

def CalcPopupShow(self, bShow, uiSerial, nSrcPlace, nXPos, nYPos, uiMaxValue, bAllowNull=False*/) -> None:
    data: "SDboEventCalcPopupShow" = None
    memset(data, 0, len(data))
    data.bShow = bShow
    data.uiSerial = uiSerial
    data.nXPos = nXPos
    data.nYPos = nYPos
    data.nSrcPlace = nSrcPlace
    data.uiMaxValue = uiMaxValue
    data.bAllowNull = bAllowNull

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCalcPopupShow
    msg.pData = void( data )

    _SendMsg(msg)

def CalcPopupResult(self, uiSerial, nSrcPlace, uiValue) -> None:
    data: "SDboEventCalcPopupResult" = None
    memset(data, 0, len(data))
    data.uiSerial = uiSerial
    data.nSrcPlace = nSrcPlace
    data.uiValue = uiValue

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCalcPopupResult
    msg.pData = void( data )

    _SendMsg(msg)

def PickedUpHide(self, nSrcPlace) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventPickedUpHide
    msg.pData = nSrcPlace

    _SendMsg(msg)

def ShopEvent(self, iType, uiSerial, ulPrice=0 */, pcName=None */, iPlace=0 */, iPosition=0 */, iOverlapCount=0 */, needItemCount=0*/) -> None:
    msg: "RWS.CMsg" = None
    TradeCart: "SDboEventShop" = None

    TradeCart.iType = iType

    TradeCart.uiSerial = uiSerial
    TradeCart.ulPrice = ulPrice
    TradeCart.pcItemName = pcName
    TradeCart.needItemCount = needItemCount

    # for server
    TradeCart.iPlace = iPlace
    TradeCart.iPosition = iPosition
    TradeCart.iOverlapCount = iOverlapCount

    msg.Id = g_EventShop
    msg.pData = (void*)&TradeCart

    _SendMsg(msg)

def DialogEvent(self, iType, iSrcPlace=0 */, iDestPlace=0 */, iUserData=0 */, iUserData2=0 */, uiUserData3=0xffffffff */, uiUserData4=0xffffffff */) -> None:
    msg: "RWS.CMsg" = None
    packet: "SDboEventDialog" = None

    packet.iType = iType

    packet.iSrcDialog = iSrcPlace
    packet.iDestDialog = iDestPlace
    packet.iUserData = iUserData
    packet.iUserData2 = iUserData2
    packet.uiUserData3 = uiUserData3
    packet.uiUserData4 = uiUserData4

    msg.Id = g_EventDialog
    msg.pData = (void*)&packet

    _SendMsg(msg)

def DialogPostEvent(self, iType, iSrcPlace=0 */, iDestPlace=0 */, iUserData=0 */, iUserData2=0 */, uiUserData3=0xffffffff */, uiUserData4=0xffffffff */) -> None:
    msg: "RWS.CMsg" = None
    packet: "SDboEventDialog" = None

    packet.iType = iType

    packet.iSrcDialog = iSrcPlace
    packet.iDestDialog = iDestPlace
    packet.iUserData = iUserData
    packet.iUserData2 = iUserData2
    packet.uiUserData3 = uiUserData3
    packet.uiUserData4 = uiUserData4

    msg.Id = g_EventPostDialog
    msg.pData = (void*)&packet

    PostMsg(msg, void(packet), len(SDboEventDialog))

def UpdateRP(self, hSerial, nRP, nMaxRP) -> None:
    data: "SDboEventUpdateRP" = None
    data.hSerial = hSerial
    data.nRP = nRP
    data.nMaxRP = nMaxRP

    SEND_MSG(g_EventUpdateRP, data)

def UpdateRPStock(self, hSerial, nRpStock, nMaxRpStock, bDropByTime=False */) -> None:
    data: "SDboEventUpdateRpStock" = None
    data.hSerial = hSerial
    data.nRpStock = nRpStock
    data.nMaxRpStock = nMaxRpStock
    data.bDropByTime = bDropByTime

    SEND_MSG(g_EventUpdateRpStock, data)

def UpdateExp(self, uiIncreasedExp, uiAcquisitionExp, uiBonusExp) -> None:
    data: "SDboEventUpdateExp" = None
    data.uiIncreasedExp = uiIncreasedExp
    data.uiAcquisitionExp = uiAcquisitionExp
    data.uiBonusExp = uiBonusExp

    SEND_MSG(g_EventUpdateExp, data)

def CharObjDelete(self, uiSerial) -> None:
    msg: "RWS.CMsg" = None

    msg.Id = g_EventCharObjDelete
    msg.pData = uiSerial

    _SendMsg(msg)

def ItemUpgradeResult(self, wResultcode, byGrade, wResultMessageCode, byStoneCount, byGuardStoneCount) -> None:
    sResult: "SDboItemUpgradeResult" = None
    sResult.wResultcode = wResultcode
    sResult.byGrade = byGrade
    sResult.wResultMessageCode = wResultMessageCode
    sResult.byStoneCount = byStoneCount
    sResult.byGuardStoneCount = byGuardStoneCount

    SEND_MSG(g_EventItemUpgradeResult, sResult)

def RegistItemUpgrade(self, hSerialID, eSrcPlace, uiSlotIdx) -> None:
    sData: "SDboRegisterItemUpgrade" = None
    sData.hSrcSerial = hSerialID
    sData.eSrcPlace = eSrcPlace
    sData.uiSrcSlotIdx = uiSlotIdx

    SEND_MSG(g_EventRegisterItemUpgrade, sData)

def ItemChangeOptionConfirmation(self) -> None:
    SEND_MSG(g_EventItemChangeOptionConfirmation, None)

def ItemChangeOptionResult(self, pItemOptionSet, byBoxCount) -> None:
    sResult: "SDboItemChangeOptionResult" = None
    sResult.pItemOptionSet = pItemOptionSet
    sResult.byBoxCount = byBoxCount

    SEND_MSG(g_EventItemChangeOptionResult, sResult)

def ItemChangeBattleAttributeResult(self, wResultCode, byBattleAttribute) -> None:
    sData: "SDboItemChangeBattleAttributeResult" = None
    sData.wResultcode = wResultCode
    sData.byBattleAttribute = byBattleAttribute

    SEND_MSG(g_EventItemChangeBattleAttributeResult, sData)

def ItemDisassembleResult(self, ahResultItem) -> None:
    sData: "SDboItemDisassembleResult" = None
    memcpy(sData.ahResultItem, ahResultItem, len(ahResultItem))

    SEND_MSG(g_EventItemDisassembleResult, sData)

def RegisterItemChangeBattleAttribute(self, hSerialID, eSrcPlace, uiSlotIdx) -> None:
    sData: "SDboRegisterItemUpgrade" = None
    sData.hSrcSerial = hSerialID
    sData.eSrcPlace = eSrcPlace
    sData.uiSrcSlotIdx = uiSlotIdx

    SEND_MSG(g_EventRegisterItemChangeBattleAttribute, sData)


def CharTitleSelectRes(self, uiTitle) -> None:
    sData: "SDboEventCharTitleSelectRes" = None
    sData.uiTitle = uiTitle

    SEND_MSG(g_EventCharTitleSelectRes, sData)

def CharTitleUpdate(self, uiTitle, bDelete) -> None:
    sData: "SDboEventCharTitleUpdate" = None
    sData.uiTitle = uiTitle
    sData.bDelete = bDelete

    SEND_MSG(g_EventCharTitleUpdate, sData)

def QuickSlotInfo(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuickSlotInfo
    msg.pData = None
    _SendMsg( msg )

def QuickSlotDelNfy(self, bySlotIdx, hSerialID=0xffffffff*/, bSendPacket=False*/) -> None:
    sData: "SDboEventQuickSlotDelNfy" = None
    sData.bySlotIdx = bySlotIdx
    sData.bSendPacket = bSendPacket

    SEND_MSG(g_EventQuickSlotDelNfy, sData)

def NPCDialogOpen(self, hSerialID, eDialog) -> None:
    sNPCDialog: "SDboNpcDialogOpen" = None
    sNPCDialog.hSerialId = hSerialID
    sNPCDialog.eDialog = eDialog

    SEND_MSG(g_EventNPCDialogOpen, sNPCDialog)

def EnterWorld(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventEndterWorld
    msg.pData = None
    _SendMsg( msg )

def MapEvent(self, iMessage, uiValue=0 */) -> None:
    sEventMap: "SDboEventMap" = None
    sEventMap.iMessage = iMessage
    sEventMap.uiValue = uiValue

    SEND_MSG(g_EventMap, sEventMap)

def UserTrade(self, byEventType, uiTarget=0xffffffff*/, uiHandle=0xffffffff*/, byCount=0*/, pData=None */) -> None:
    sEventUserTrade: "SDboEventUserTrade" = None

    sEventUserTrade.byEventType = byEventType
    sEventUserTrade.uiTarget = uiTarget
    sEventUserTrade.uiHandle = uiHandle
    sEventUserTrade.byCount = byCount
    sEventUserTrade.pData = pData

    SEND_MSG(g_EventUserTrade, sEventUserTrade)

def ServerCharDialog(self, uiSerial, byDialogType, uiTextTblIdx, bIsRefSpeechTable, wTextLen, pTextData) -> None:
    sCharDialog: "SDboEventServerCharDialog" = None

    sCharDialog.uiSerial = uiSerial
    sCharDialog.byDialogType = byDialogType
    sCharDialog.uiTextTblIdx = uiTextTblIdx
    sCharDialog.bIsRefSpeechTable = bIsRefSpeechTable
    sCharDialog.wTextLen = wTextLen
    sCharDialog.pTextData = pTextData

    SEND_MSG(g_EventServerCharDialog, sCharDialog)

def OpenHelpWindow(self, uiTableIndex) -> None:
    sOpenHelpWindow: "SDboEventOpenHelpWindow" = None
    sOpenHelpWindow.uiTableIndex = uiTableIndex

    SEND_MSG(g_EventOpenHelpWindow, sOpenHelpWindow)

def OpenHelpContent(self, uiDialogType) -> None:
    sData: "SDboEventOpenHelpContent" = None
    sData.uiDialogType = uiDialogType

    SEND_MSG( g_EventOpenHelpContent, sData )

def EnableItemIcon(self, bEnable, ePlace, uiSlotIdx, nPlaceIdx=-1 */) -> None:
    sEnableItemIcon: "SDboEventEnableItemIcon" = None
    sEnableItemIcon.bEnable = bEnable
    sEnableItemIcon.ePlace = ePlace
    sEnableItemIcon.uiSlotIdx = uiSlotIdx
    sEnableItemIcon.nPlaceIdx = nPlaceIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventEnableItemIcon
    msg.pData = sEnableItemIcon
    _SendMsg(msg)

#
# \brief
def CapsuleLockItem(self, bEnable, ePlace, uiSlotIdx, nPlaceIdx=-1 */) -> None:
    sData: "SDboEventCapsuleLockItem" = None

    sData.bEnable = bEnable
    sData.ePlace = ePlace
    sData.uiSlotidx = uiSlotIdx
    sData.nPlaceIdx = nPlaceIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCapsuleLockItem
    msg.pData = sData
    _SendMsg(msg)

def CapsuleLockItemWithoutBag(self, bEnable, hItem) -> None:
    sData: "SDboEventCapsuleLockItemWithoutBag" = None
    sData.bEnable = bEnable
    sData.hItem = hItem

    SEND_MSG( g_EventCapsuleLockItemWithoutBag, sData )

def DirectMoveIcon(self, uiSrcSerial, eSrcPlace, eDestPlace, uiSrcSlotIdx, uiSrcStackCount) -> None:
    sDirectMoveIcon: "SDboEventDirectMoveIcon" = None
    sDirectMoveIcon.uiSrcSerial = uiSrcSerial
    sDirectMoveIcon.eSrcPlace = eSrcPlace
    sDirectMoveIcon.eDestPlace = eDestPlace
    sDirectMoveIcon.uiSrcSlotIdx = uiSrcSlotIdx
    sDirectMoveIcon.uiSrcStackCount = uiSrcStackCount

    msg: "RWS.CMsg" = None
    msg.Id = g_EventDirectMoveIcon
    msg.pData = sDirectMoveIcon
    _SendMsg(msg)

def PrivateShopSelectNfy(self, uiPrivateShopPos, uiItemState) -> None:
    sPrivateShopItemSelect: "SDboEventPrivateShopSelectNfy" = None
    sPrivateShopItemSelect.uiPrivateShopPos = uiPrivateShopPos
    sPrivateShopItemSelect.uiItemState = uiItemState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopSelectNfy
    msg.pData = sPrivateShopItemSelect
    _SendMsg(msg)

def RegPrivateShopCartItem(self, uiSerial, uiPlace, uiPos, uiStackCount, uiPrice, pData) -> None:
    sRegPrivateShopCartItem: "SDboEventRegPrivateShopCartItem" = None
    sRegPrivateShopCartItem.uiSerial = uiSerial
    sRegPrivateShopCartItem.uiPlace = uiPlace
    sRegPrivateShopCartItem.uiPos = uiPos
    sRegPrivateShopCartItem.uiStackCount= uiStackCount
    sRegPrivateShopCartItem.uiPrice = uiPrice
    sRegPrivateShopCartItem.pData = pData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRegPrivateShopCartItem
    msg.pData = sRegPrivateShopCartItem
    _SendMsg(msg)

def RegPrivateShopItem(self, uiPlace, uiIndex, uiPos) -> None:
    sRegPrivateShopItem: "SDboEventRegPrivateShopItem" = None
    sRegPrivateShopItem.uiPlace = uiPlace
    sRegPrivateShopItem.uiIndex = uiIndex
    sRegPrivateShopItem.uiPos = uiPos

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRegPrivateShopItem
    msg.pData = sRegPrivateShopItem
    _SendMsg(msg)

def PrivateShopBusinessStart(self, uiType, uiShopOwner, pwcTargetName, pPrivateShopItemData, pGui) -> None:
    sPrivateShopBusinessStart: "SDboEventPrivateShopBusinessStart" = None
    sPrivateShopBusinessStart.uiType = uiType
    sPrivateShopBusinessStart.uiShopOwner = uiShopOwner
    swprintf_s(sPrivateShopBusinessStart.awcTargetName, NTL_MAX_SIZE_CHAR_NAME+1, L"%s", pwcTargetName)
    sPrivateShopBusinessStart.pPrivateShopItemData = pPrivateShopItemData
    sPrivateShopBusinessStart.pGui = pGui

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopBusinessStart
    msg.pData = void( sPrivateShopBusinessStart )
    _SendMsg( msg )

def PrivateShopBusinessFluctuations(self, uiType, pPrivateShopItemData, uiStartPrice) -> None:
    sPrivateShopBusinessFluctuations: "SDboEventPrivateShopBusinessFluctuations" = None
    sPrivateShopBusinessFluctuations.uiType = uiType
    sPrivateShopBusinessFluctuations.pPrivateShopItemData = pPrivateShopItemData
    sPrivateShopBusinessFluctuations.uiStartPrice = uiStartPrice

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopBusinessFluctuations
    msg.pData = void( sPrivateShopBusinessFluctuations )
    _SendMsg( msg )

def PrivateShopBusinessCloseNfy(self, uiShopOwner) -> None:
    sPrivateShopBusinessCloseWindow: "SDboEventPrivateShopBusinessCloseWindowNfy" = None
    sPrivateShopBusinessCloseWindow.uiShopOwner = uiShopOwner

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopBusinessCloseWindow
    msg.pData = void( sPrivateShopBusinessCloseWindow )
    _SendMsg( msg )


def BackboardEvent(self, uiMessage, byValue=0 */, byValue2=0 */, byValue3=0 */) -> None:
    sBackboard: "SDboEventBackboard" = None
    sBackboard.uiMessage = uiMessage
    sBackboard.byValue = byValue
    sBackboard.byValue2 = byValue2
    sBackboard.byValue3 = byValue3

    msg: "RWS.CMsg" = None
    msg.Id = g_EventBackboard
    msg.pData = sBackboard
    _SendMsg(msg)

def SummonPet(self, bCreate, uiSerialID) -> None:
    sSummonPet: "SDboEventSummonPet" = None
    sSummonPet.bCreate = bCreate
    sSummonPet.uiSerialID = uiSerialID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSummonPet
    msg.pData = sSummonPet
    _SendMsg(msg)

def OpenSendMail(self, pwcTargetName) -> None:
    sOpenSendMail: "SDboEventOpenSendMail" = None
    wcscpy_s(sOpenSendMail.awcTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, pwcTargetName)

    msg: "RWS.CMsg" = None
    msg.Id = g_EventOpenSendMail
    msg.pData = sOpenSendMail
    _SendMsg(msg)

def ReadingMail(self, uiMailID, bReading) -> None:
    sReadingMail: "SDboEventReadingMail" = None
    sReadingMail.uiMailID = uiMailID
    sReadingMail.bReading = bReading

    msg: "RWS.CMsg" = None
    msg.Id = g_EventReadingMail
    msg.pData = sReadingMail
    _SendMsg(msg)

def MailSlotUpdate(self, byType, uiParam1, uiParam2) -> None:
    sData: "SDboEventMailSlotUpdate" = None
    sData.byType = byType
    sData.uiParam1 = uiParam1
    sData.uiParam2 = uiParam2

    def SEND_MSG(g_EventMailSlotUpdate, sData):
        pass  # TODO(snake): port the rest of this

    def QuestMessage(self, uiValue, uiValue2) -> None:
        sQuestMessage: "SDboEventQuestMessage" = None
        sQuestMessage.uiValue = uiValue
        sQuestMessage.uiValue2 = uiValue2

        msg: "RWS.CMsg" = None
        msg.Id = g_EventQuestMessage
        msg.pData = void(sQuestMessage)
        _SendMsg(msg)

def QuestMessage(self, pQuestInfo, uiEventGenType, uiID) -> None:
    sQuestMessage: "SDboEventQuestMessage2" = None
    sQuestMessage.pQuestInfo = pQuestInfo
    sQuestMessage.uiEventGenType = uiEventGenType
    sQuestMessage.uiID = uiID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestMessage2
    msg.pData = void(sQuestMessage)
    _SendMsg(msg)

def RpBonusSetup(self, iXPos, iYPos, pData) -> None:
    sRpBonus: "SDboEventRpBonusSetup" = None
    sRpBonus.iXPos = iXPos
    sRpBonus.iYPos = iYPos
    sRpBonus.pData = pData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRpBonusSetup
    msg.pData = void( sRpBonus )
    _SendMsg( msg )

#
# \brief RpBonus setup UI show event
# \param pData (CNtlSobSkillIcon*)
def RpBonusSelect(self, pData) -> None:
    SEND_MSG( g_EventRpBonusSelect, pData)

def RpBonusAuto(self, byRpBonusType) -> None:
    sRpBonus: "SDboEventRpBonusAuto" = None
    sRpBonus.byRpBonusType = byRpBonusType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRpBonusAuto
    msg.pData = void( sRpBonus )
    _SendMsg( msg )

def TargetStatusRefresh(self, arg1) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventTargetStatusRefresh
    msg.pData = None
    _SendMsg( msg )

def RankBattleRankListRes(self, wResultCode, dwPage, byCompareDay, byRankInfoCount, wRankInfo, sData) -> None:
    sRankBattleRankListRes: "SDboEventRankBattleRankListRes" = None
    sRankBattleRankListRes.wResultCode = wResultCode
    sRankBattleRankListRes.dwPage = dwPage
    sRankBattleRankListRes.byCompareDay = byCompareDay
    sRankBattleRankListRes.byRankInfoCount = byRankInfoCount
    sRankBattleRankListRes.wRankInfo = wRankInfo
    sRankBattleRankListRes.sData = sData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRankBattleRankListRes
    msg.pData = void( sRankBattleRankListRes )
    _SendMsg( msg )

def RankBattleRankFindCharacterRes(self, wResultCode, dwPage, byCompareDay, pwsCharName, byRankInfoCount, wRankInfo, sData) -> None:
    sRankBattleRankFindCharacterRes: "SDboEventRankBattleRankFindCharacterRes" = None
    sRankBattleRankFindCharacterRes.wResultCode = wResultCode
    sRankBattleRankFindCharacterRes.dwPage = dwPage
    sRankBattleRankFindCharacterRes.byCompareDay = byCompareDay
    sRankBattleRankFindCharacterRes.pwsCharName = pwsCharName
    sRankBattleRankFindCharacterRes.byRankInfoCount = byRankInfoCount
    sRankBattleRankFindCharacterRes.wRankInfo = wRankInfo
    sRankBattleRankFindCharacterRes.sData = sData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRankBattleRankFindCharacterRes
    msg.pData = void( sRankBattleRankFindCharacterRes )
    _SendMsg( msg )

def RankBattleRankCompareDayRes(self, wResultCode, dwPage, byCompareDay, bIsFullList, byInfoCount, wRankInfo, wCompareInfo, sData) -> None:
    sRankBattleRankCompareDayRes: "SDboEventRankBattleRankCompareDayRes" = None
    sRankBattleRankCompareDayRes.wResultCode = wResultCode
    sRankBattleRankCompareDayRes.dwPage = dwPage
    sRankBattleRankCompareDayRes.byCompareDay = byCompareDay
    sRankBattleRankCompareDayRes.bIsFullList = bIsFullList
    sRankBattleRankCompareDayRes.byInfoCount = byInfoCount
    sRankBattleRankCompareDayRes.wRankInfo = wRankInfo
    sRankBattleRankCompareDayRes.wCompareInfo = wCompareInfo
    sRankBattleRankCompareDayRes.sData = sData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRankBattleRankCompareDayRes
    msg.pData = void( sRankBattleRankCompareDayRes )
    _SendMsg( msg )


def RankBoardDisable(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventRankBoardDisable
    msg.pData = None
    _SendMsg( msg )

def ZennyLootingEffect(self, uiZenny) -> None:
    sData: "SDboEventZennyLootingEffect" = None
    sData.uiZenny = uiZenny

    msg: "RWS.CMsg" = None
    msg.Id = g_EventZennyLootingEffect
    msg.pData = sData
    _SendMsg( msg )

#
# \brief Item created effect event
# \param hSerial		(RwUInt32) item serial code
# \param ucBagIdx		(RwUInt8) bag index number
# \param ucSlotIdx		(RwUInt8) slot position index
# \param bGambleUse		(RwBool) gamble effect
# \remarks RwBool parameter bGambleUse added for gamble item effect.
def ItemCreatedEffect(self, hSerial, ucBagIdx, ucSlotIdx) -> None:
    sData: "SDboEventItemCreatedEffect" = None
    sData.hSerial = hSerial
    sData.ucBagIdx = ucBagIdx
    sData.ucSlotIdx = ucSlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventItemCreatedEffect
    msg.pData = sData
    _SendMsg( msg )

def SideDialogEvent(self, byMessage, uiSrcSDialog, uiDestSDialog, uiExData=0 */) -> None:
    sData: "SDBoEventSideDialog" = None
    sData.byMessage = byMessage
    sData.uiSrcSDialog = uiSrcSDialog
    sData.uiDestSDialog = uiDestSDialog
    sData.uiExData = uiExData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSideDialog
    msg.pData = sData
    _SendMsg( msg )

def TMQRecordListRes(self, wResultCode, tmqTblidx, byDifficult, byTeamCount, paData) -> None:
    sData: "SDboEventTMQRecordListRes" = None
    sData.wResultCode = wResultCode
    sData.tmqTblidx = tmqTblidx
    sData.byDifficult = byDifficult
    sData.byTeamCount = byTeamCount
    sData.paTeam = paData

    SEND_MSG( g_EventTMQRecordListRes, sData )

def TMQMemberListRes(self, wResultCode, tmqTblidx, byDifficult, byRank, pData) -> None:
    sData: "SDboEventTMQMemberListRes" = None
    sData.wResultCode = wResultCode
    sData.tmqTblidx = tmqTblidx
    sData.byDifficult = byDifficult
    sData.byRank = byRank
    sData.pTeam = pData

    SEND_MSG( g_EventTMQMemberListRes, sData )

def BudokaiNews(self, bShow, byType=0xFF*/) -> None:
    sData: "SDboEventBudokaiNews" = None
    sData.bShow = bShow
    sData.byType = byType

    SEND_MSG( g_EventBudokaiNews, sData )

def BudokaiPrizeWinnerName(self, byMatchType, wWinner, wSecondWinner, pData) -> None:
    sData: "SDboEventBudokaiPrizeWinnerName" = None

    sData.byMatchType = byMatchType
    sData.wWinner = wWinner
    sData.wSecondWinner = wSecondWinner
    sData.pData = pData

    SEND_MSG( g_EventBudokaiPrizeWinnerName, sData )

def BudokaiTournamentIndividualList(self, wEntryTeam_var, byMatchDataCount, wMatchData_var, pData) -> None:
    sData: "SDboEventBudokaiTournamentIndividualList" = None
    sData.wEntryTeam_var = wEntryTeam_var
    sData.byMatchDataCount = byMatchDataCount
    sData.wMatchData_var = wMatchData_var
    sData.pData = pData

    SEND_MSG( g_EventBudokaiTournamentIndividualList, sData )

def BudokaiTournamentIndividualInfo(self, wTeamType, pData) -> None:
    sData: "SDboEventBudokaiTournamentIndividualInfo" = None
    sData.wTeamType[MATCH_TEAM_TYPE_TEAM1] = wTeamType[MATCH_TEAM_TYPE_TEAM1]
    sData.wTeamType[MATCH_TEAM_TYPE_TEAM2] = wTeamType[MATCH_TEAM_TYPE_TEAM2]
    sData.pData = pData

    SEND_MSG( g_EventBudokaiTournamentIndividualInfo, sData )

def BudokaiTournamentTeamList(self, wEntryTeam_var, byMatchDataCount, wMatchData_var, pData) -> None:
    sData: "SDboEventBudokaiTournamentTeamList" = None
    sData.wEntryTeam_var = wEntryTeam_var
    sData.byMatchDataCount = byMatchDataCount
    sData.wMatchData_var = wMatchData_var
    sData.pData = pData

    SEND_MSG( g_EventBudokaiTournamentTeamList, sData )

def BudokaiTournamentTeamInfo(self, wTeamType, pData) -> None:
    sData: "SDboEventBudokaiTournamentTeamInfo" = None
    sData.wTeamType[MATCH_TEAM_TYPE_TEAM1] = wTeamType[MATCH_TEAM_TYPE_TEAM1]
    sData.wTeamType[MATCH_TEAM_TYPE_TEAM2] = wTeamType[MATCH_TEAM_TYPE_TEAM2]
    sData.pData = pData

    SEND_MSG( g_EventBudokaiTournamentTeamInfo, sData )

def ScriptLinkNotify(self, byType, byAction, pwcValue) -> None:
    sData: "SDboEventScriptLinkNotify" = None
    sData.byType = byType
    sData.byAction = byAction
    .CopyMemory( sData.wszValue, pwcValue, len(WCHAR) * DBO_MAX_LENGTH_FILE )

    SEND_MSG( g_EventScriptLinkNotify, sData )

def DiceStart(self, byWorkID, pExData=None */) -> None:
    sData: "SDboEventDiceStart" = None
    sData.byWorkID = byWorkID
    sData.pExData = pExData

    SEND_MSG( g_EventDiceStart, sData )

def DiceResult(self, hHandle, byWorkID, byResultNum) -> None:
    sData: "SDboEventDiceResult" = None
    sData.hHandle = hHandle
    sData.byWorkID = byWorkID
    sData.byResultNum = byResultNum

    SEND_MSG( g_EventDiceResult, sData )

def DiceResultShow(self, hHandle, byWorkID, byResultNum) -> None:
    sData: "SDboEventDiceResultShow" = None
    sData.hHandle = hHandle
    sData.byWorkID = byWorkID
    sData.byResultNum = byResultNum

    SEND_MSG( g_EventDiceResultShow, sData )

def DiceRequestResulttoServer(self, byWorkID) -> None:
    sData: "SDboEventDiceRequesttoServer" = None
    sData.byWorkID = byWorkID

    SEND_MSG( g_EventDiceRollReqtoServer, sData )

def ShopGambleBuyRes(self, wResultCode, hHandle, hItem) -> None:
    sData: "SDboEventShopGambleBuyRes" = None
    sData.wResultCode = wResultCode
    sData.hHandle = hHandle
    sData.hItem = hItem

    SEND_MSG( g_EventShopGambleBuyRes, sData )

def GambleUseEffect(self, ucBagIdx, ucSlotIdx, hCreateSerial, pcEffectFile) -> None:
    sData: "SDboEventGambleUseEffect" = None
    sData.ucBagIdx = ucBagIdx
    sData.ucSlotIdx = ucSlotIdx
    sData.hCreateSerial = hCreateSerial
    sprintf_s( sData.szEffectFile, DBO_MAX_LENGTH_ITEM_ICON_NAME+1, "%s", pcEffectFile )

    SEND_MSG( g_EventGambleUseEffect, sData )

def RegMailAttatchItem(self, hHandle, uiPlace, uiIndex, uiPos) -> None:
    sData: "SDboEventRegMailAttachItem" = None
    sData.hHandle = hHandle
    sData.uiPlace = uiPlace
    sData.uiIndex = uiIndex
    sData.uiPos = uiPos

    SEND_MSG( g_EventRegMailAttachItem, sData )

def RegBindSealingItem(self, hHandle, uiPlace, uiIndex, uiPos) -> None:
    sData: "SDboEventRegMailAttachItem" = None
    sData.hHandle = hHandle
    sData.uiPlace = uiPlace
    sData.uiIndex = uiIndex
    sData.uiPos = uiPos

    SEND_MSG(g_EventRegBindSealingAttachItem, sData)

def RegHoiPoiMixMaterialItem(self, hHandle, uiPlace, uiIndex, uiPos) -> None:
    sData: "SDboEventRegMailAttachItem" = None
    sData.hHandle = hHandle
    sData.uiPlace = uiPlace
    sData.uiIndex = uiIndex
    sData.uiPos = uiPos

    SEND_MSG(g_EventRegHoiPoiMixMaterialItem, sData)

def RegCCBDCouponItem(self, hHandle, uiPlace, uiIndex, uiPos) -> None:
    sData: "SDboEventRegMailAttachItem" = None
    sData.hHandle = hHandle
    sData.uiPlace = uiPlace
    sData.uiIndex = uiIndex
    sData.uiPos = uiPos

    SEND_MSG(g_EventRegCCBDCouponItem, sData)

def RegOptionReconstructItem(self, hHandle, uiPlace, uiIndex, uiPos) -> None:
    sData: "SDboEventRegMailAttachItem" = None
    sData.hHandle = hHandle
    sData.uiPlace = uiPlace
    sData.uiIndex = uiIndex
    sData.uiPos = uiPos

    SEND_MSG(g_EventRegOptionReconstructItem, sData)

def EventOpenQuickTeleport(self, hHandle, uiPlace, uiIndex, uiPos) -> None:
    sData: "SDboEventRegMailAttachItem" = None
    sData.hHandle = hHandle
    sData.uiPlace = uiPlace
    sData.uiIndex = uiIndex
    sData.uiPos = uiPos

    SEND_MSG(g_EventOpenQuickTeleport, sData)

def EventQuickTeleportLoad(self, byCount, asData) -> None:
    sData: "SDboEventQuickTeleportLoad" = None
    sData.byCount = byCount
    sData.asData = asData

    SEND_MSG(g_EventQuickTeleportLoad, sData)

def EventQuickTeleportUpdate(self, asData) -> None:
    sData: "SDboEventQuickTeleportUpdate" = None
    sData.asData = asData

    SEND_MSG(g_EventQuickTeleportUpdate, sData)

def EventQuickTeleportDelete(self, bySlot) -> None:
    sData: "SDboEventQuickTeleportDeleteAndMove" = None
    sData.bySlot = bySlot

    SEND_MSG(g_EventQuickTeleportDelete, sData)

def EventQuickTeleportMove(self, bySlot) -> None:
    sData: "SDboEventQuickTeleportDeleteAndMove" = None
    sData.bySlot = bySlot

    SEND_MSG(g_EventQuickTeleportMove, sData)

def RegAuctionHouseItem(self, hHandle, uiPlace, uiIndex, uiPos) -> None:
    sData: "SDboEventRegMailAttachItem" = None
    sData.hHandle = hHandle
    sData.uiPlace = uiPlace
    sData.uiIndex = uiIndex
    sData.uiPos = uiPos

    SEND_MSG(g_EventRegAuctionHouseItem, sData)

def PetitionEvent(self, uiEventType) -> None:
    sData: "SDboEventPetition" = None
    sData.uiEventType = uiEventType

    SEND_MSG( g_EventPetition, sData )

def PetitionPostEvent(self, uiEventType) -> None:
    sData: "SDboEventPetition" = None
    sData.uiEventType = uiEventType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPetition
    msg.pData = void(sData)

    PostMsg(msg, void(sData), len(SDboEventPetition))

def TeleportProposalNfy(self, pNotify) -> None:
    SEND_MSG( g_EventTeleportProposalNfy, pNotify )

def TeleportConfirmRes(self, pResult) -> None:
    SEND_MSG( g_EventTeleportConfirmRes, pResult)

def ObserverMenu(self, byEventType, hHandle=INVALID_SERIAL_ID */, uiValue=0xffffffff */, pExdata=None */) -> None:
    sData: "SDboEventObserverMenu" = None
    sData.byEventType = byEventType
    sData.hHandle = hHandle
    sData.uiValue = uiValue
    sData.pExdata = pExdata

    SEND_MSG( g_EventObserverMenu, sData )

def ObserverMenuPost(self, byEventType, hHandle=INVALID_SERIAL_ID */, uiValue=0xffffffff */) -> None:
    sData: "SDboEventObserverMenu" = None
    sData.byEventType = byEventType
    sData.hHandle = hHandle
    sData.uiValue = uiValue

    msg: "RWS.CMsg" = None
    msg.Id = g_EventObserverMenu
    msg.pData = void(sData)

    PostMsg(msg, void(sData), len(sData))

def RPCharge(self, bIncrease, bStop) -> None:
    sData: "SDboEventRPCharge" = None
    sData.bIncrease = bIncrease
    sData.bStop = bStop

    SEND_MSG( g_EventRPCharge, sData )

def BattleCombatMode(self, bCombatMode) -> None:
    sData: "SDboEventBattleCombatMode" = None
    sData.bCombatMode = bCombatMode

    SEND_MSG(g_EventBattleCombatMode, sData)

def ItemIdentifyEffect(self, bHandle, hHandle=INVALID_SERIAL_ID */, byPlace=0xFF */, byPos=0xFF */) -> None:
    sData: "SDboEventItemIdentifyEffect" = None
    sData.bHandle = bHandle
    sData.hItemHandle = hHandle
    sData.byPlace = byPlace
    sData.byPos = byPos

    SEND_MSG( g_EventItemIdentifyEffect, sData )

def HoipoiMixItemMake(self, wResultCode, itemTblidx, hObject, idxRecipe, hItem) -> None:
    sData: "SDboEventHoipoiMixItemMakeRes" = None
    sData.wResultCode = wResultCode
    sData.itemTblidx = itemTblidx
    sData.hObject = hObject
    sData.idxRecipeTbl = idxRecipe
    sData.hItem = hItem

    SEND_MSG( g_EventHoipoiMixItemMakeRes, sData )

def HoipoiMixStartCreate(self, idxRecipeTbl) -> None:
    sData: "SDboEventHoipoiMixCreateStart" = None
    sData.idxRecipeTbl = idxRecipeTbl

    SEND_MSG( g_EventHoipoiMixCreateStart, sData )

def HintSideViewClosed(self) -> None:
    SEND_MSG( g_EventHintViewClosed, None )

def LoadingEvent(self, byMessage) -> None:
    sData: "SDboEventLoading" = None
    sData.byMessage = byMessage

    SEND_MSG( g_EventLoading, sData )

def UpdateNetPy(self, netPy, dwAccumulationNetP, timeNextGainTime) -> None:
    data: "SDboEventUpdateNetPy" = None
    data.netPy = netPy
    data.dwAccumlationNetPy = dwAccumulationNetP
    data.timeNextGainTime = timeNextGainTime

    SEND_MSG(g_EventUpdateNetPy, data)

def NetMarbleMemberShipNfy(self) -> None:
    SEND_MSG(g_EventNetMarbleMemberShipNfy, None)

def NetPyShopEvent(self, byType, uiSerial, ulPrice=0*/, pcName=None*/, iPlace=0*/, iPosition=0 */, iOverlapCount=0*/) -> None:
    sData: "SDboEventNetPyShopEvent" = None
    sData.byEventType = byType
    sData.uiSerial = uiSerial
    sData.ulPrice = ulPrice
    sData.pcItemName = pcName
    sData.nPlace = iPlace
    sData.nPosition = iPosition
    sData.nOverlapCount = iOverlapCount

    SEND_MSG( g_EventNetPyShopEvent, sData )

def GiftShopEvent(self, byType, uiSerial, ulPrice=0*/, pcName=None*/, iPlace=0*/, iPosition=0 */, iOverlapCount=0*/) -> None:
    sData: "SDboEventGiftShopEvent" = None
    sData.byEventType = byType
    sData.uiSerial = uiSerial
    sData.ulPrice = ulPrice
    sData.pcItemName = pcName
    sData.nPlace = iPlace
    sData.nPosition = iPosition
    sData.nOverlapCount = iOverlapCount

    SEND_MSG( g_EventGiftShopEvent, sData )

def DynamicFieldCount(self, dwCurCount, dwMaxCount, nEventTime, byBossCount) -> None:
    sData: "SDboEventDynamicFieldCount" = None
    sData.dwCurCount = dwCurCount
    sData.dwMaxCount = dwMaxCount
    sData.nEventTime = nEventTime
    sData.byBossCount = byBossCount

    SEND_MSG( g_EventDynamicFieldCount, sData )

def DynamicFieldBossPosition(self, byBossCount, paBossInfo) -> None:
    sData: "SDboEventDynamicFieldBossPosition" = None
    sData.byBossCount = (paBossInfo == None) ? 0 : byBossCount
    if sData.byBossCount > NTL_MAX_DYNAMIC_BOSS:
        sData.byBossCount = NTL_MAX_DYNAMIC_BOSS
    sData.paBossInfo = paBossInfo

    SEND_MSG( g_EventDynamicFieldBossPosition, sData )

def DBScramble(self, byEventType) -> None:
    sData: "SDboEventDBScramble" = None
    sData.byEventType = byEventType

    SEND_MSG( g_EventDBScramble, sData )

# CommercialExtend command Event
def StartProcessBuyDurItemNPC(self, uiItemIdx, uiNPCSerial, ShopBuyCart) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sExData: "SDboEventCommercialExtendNPCData" = None
    sData.eCommandType = eSTART_PROCESS_BUY_NPC_DURATION_ITEM
    sData.pData = sExData
    sExData.uiItemIdx = uiItemIdx
    sExData.uiNPCSerial = uiNPCSerial
    sExData.ShopBuyCart = ShopBuyCart

    SEND_MSG( g_EventCommercialExtendCommand, sData )

def StartProcessBuyDurItemNetpy(self, uiItemIdx, uiMerchantTblidx, byMerchanSlotPos) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sExData: "SDboEventCommercialExtendNetpyData" = None
    sData.eCommandType = eSTART_PROCESS_BUY_NETPY_DURATION_ITEM
    sData.pData = sExData
    sExData.uiItemIdx = uiItemIdx
    sExData.uiMerchantTblidx = uiMerchantTblidx
    sExData.byMerchanSlotPos = byMerchanSlotPos

    SEND_MSG( g_EventCommercialExtendCommand, sData )

def StartProcessMoveDurItem(self, uiItemIdx, uiProductId) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sExData: "SDboEventCommercialExtendYardratData" = None
    sData.eCommandType = eSTART_PROCESS_MOVE_DURATION_ITEM
    sData.pData = sExData
    sExData.uiItemIdx = uiItemIdx
    sExData.uiProductId = uiProductId

    SEND_MSG( g_EventCommercialExtendCommand, sData )

def SetDurItemOfCommercialExtend(self, uiItemIdx) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sData.eCommandType = eSET_DURATION_ITEM
    sData.pData = uiItemIdx

    SEND_MSG( g_EventCommercialExtendCommand, sData )

def SetDurExtendTargetItemOfCommercialExtend(self, pNtlSobItem) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sData.eCommandType = eSET_DURATION_EXTEND_TARGET_ITEM
    sData.pData = pNtlSobItem

    SEND_MSG( g_EventCommercialExtendCommand, sData )

def ChangeCommercialExtendmode(self, iMode) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sData.eCommandType = eCHANGE_COMMERCIALEXTEND_MODE
    sData.pData = iMode

    SEND_MSG( g_EventCommercialExtendCommand, sData )

def OpenCommercialExtendGui(self, iMode, uiItemIdx) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sExData: "SDboEventCommercialExtendOpenData" = None
    sData.eCommandType = eOPEN_COMMERCIALEXTEND_DIALOG
    sData.pData = sExData
    sExData.iMode = iMode
    sExData.uiItemIdx = uiItemIdx

    SEND_MSG( g_EventCommercialExtendCommand, sData )


def HLShopEvent(self, byType, dwCash) -> None:
    sData: "SDboEventHLShopEvent" = None
    sData.byEventType = byType
    sData.dwCash = dwCash

    SEND_MSG(g_EventHLShopEvent, sData)

def HLShopEventBuy(self, bConfirm, hlsItemIdx) -> None:
    sData: "SDboEventHLShopEventBuy" = None
    sData.bConfirm = bConfirm
    sData.hlsItemIdx = hlsItemIdx

    SEND_MSG(g_EventHLShopEventBuy, sData)

def HLShopEventGift(self, bConfirm, hlsItemIdx, wchPlayer) -> None:
    sData: "SDboEventHLShopEventGift" = None
    sData.bConfirm = bConfirm
    sData.hlsItemIdx = hlsItemIdx
    NTL_SAFE_WCSCPY(sData.wchPlayer, wchPlayer)

    SEND_MSG(g_EventHLShopEventGift, sData)

def HLShopEventItemInfo(self, byCount, aInfo) -> None:
    sData: "SDboEventHLShopEventItemInfo" = None
    sData.byCount = byCount
    sData.aInfo = aInfo

    SEND_MSG(g_EventHLShopEventItemInfo, sData)

def HLShopEventItemInfoRes(self) -> None:
    SEND_MSG(g_EventHLShopEventItemInfoRes, None)

def HLShopEventItemBuyRes(self, dwRemainingCash) -> None:
    sData: "SDboEventHLShopEventItemBuyRes" = None
    sData.dwCash = dwRemainingCash

    SEND_MSG(g_EventHLShopEventItemBuyRes, sData)

def HLShopEventItemGiftRes(self, dwRemainingCash) -> None:
    sData: "SDboEventHLShopEventItemGiftRes" = None
    sData.dwCash = dwRemainingCash

    SEND_MSG(g_EventHLShopEventItemGiftRes, sData)

def HLShopSelectCategory(self, iCategory) -> None:
    sData: "SDboEventHLShopSelectCategory" = None
    sData.Category = iCategory

    SEND_MSG(g_EventHLShopEventSelect, sData)

def HLShopWaguEventInfo(self, pData, Name, Index) -> None:
    sData: "SDboEventHLShopEventWaguInfo" = None
    sData.pData = pData
    sData.Name = Name
    sData.index = Index

    SEND_MSG(g_EventHLShopEventWaguInfo, sData)

def WaguMachinesInfo(self, pData) -> None:
    SEND_MSG(g_EventWaguMachineInfo, pData)

def WaguMachinesExcute(self, Count, MachineIndex, Type, NeedCoin) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sExData: "SDboEventWaguExcuteData" = None
    sData.eCommandType = eWAGU_EXCUTE
    sData.pData = sExData

    sExData.Count = Count
    sExData.MachineIndex = MachineIndex
    sExData.Type = Type
    sExData.NeedCoin = NeedCoin

    SEND_MSG(g_EventCommercialExtendCommand, sData)

def WaguExcuteRes(self) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sData.eCommandType = eWAGU_EXCUTE_RES
    sData.pData = None

    SEND_MSG(g_EventCommercialExtendCommand, sData)

def WaguMachinesExcuteRes(self, pData) -> None:
    SEND_MSG(g_EventWaguExcuteRes, pData)

def WaguWinnerInfoRes(self, pData) -> None:
    SEND_MSG(g_EventWaguWinnerInfoRes, pData)

def HlsCoinUpdateInfo(self, Coin, Type) -> None:
    sData: "SDboEventHlsCoinUpdate" = None
    sData.Coin = Coin
    sData.Type = Type

    SEND_MSG(g_EventHlsCoinUpdateInfo, sData)

def HLShopEventItemMoveRes(self, qwProductId) -> None:
    sData: "SDboEventHLShopEventItemMoveRes" = None
    sData.qwProductId = qwProductId

    SEND_MSG(g_EventHLShopEventItemMoveRes, sData)

def HLShopEventItemUseRes(self, qwProductId) -> None:
    sData: "SDboEventHLShopEventItemMoveRes" = None
    sData.qwProductId = qwProductId

    SEND_MSG(g_EventHLShopEventItemUseRes, sData)

def HLShopEventItemAddNfy(self, aInfo) -> None:
    sData: "SDboEventHLShopEventItemAddNfy" = None
    sData.aInfo = aInfo

    SEND_MSG(g_EventHLShopEventItemAddNfy, sData)

def HLShopEventItemDelNfy(self, qwProductId) -> None:
    sData: "SDboEventHLShopEventItemDelNfy" = None
    sData.qwProductId = qwProductId

    SEND_MSG(g_EventHLShopEventItemDelNfy, sData)

# open BagGui, ScouterBackgroundGui, ...
def OpenBagGui(self) -> None:
    SEND_MSG(g_EventOpenBagGui, None)

def OpenScouterBackgroundGui(self) -> None:
    SEND_MSG(g_EventOpenScouterBackgroundGui, None)

def BroadCast(self, MsgType, pData) -> None:
    sData: "SDboEventBroadCastNfy" = None

    sData.MsgType = MsgType
    sData.pData = pData

    SEND_MSG(g_EventBroadCastNfy, sData)

# Mascot
def MascotRegister(self, mascotdata) -> None:
    sData: "SDboEventMascotRegister" = None
    sData.mascotdata = mascotdata

    SEND_MSG(g_EventMascotRegister, sData)

def DeleteMascot(self, index) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sMascotData: "SDboEventMascotOperate" = None
    sData.eCommandType = eDELETE_MASCOT
    sData.pData = sMascotData
    sMascotData.index = index

    SEND_MSG(g_EventCommercialExtendCommand, sData)

def DeleteMascotRes(self, index) -> None:
    sData: "SDboEventMascotOperate" = None
    sData.index = index

    SEND_MSG(g_EventMascotDelete, sData)

def SummonMascot(self, index) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sMascotData: "SDboEventMascotOperate" = None
    sData.eCommandType = eSUMMON_MASCOT
    sData.pData = sMascotData
    sMascotData.index = index

    SEND_MSG(g_EventCommercialExtendCommand, sData)

def MascotSummonRes(self, index) -> None:
    sData: "SDboEventMascotOperate" = None
    sData.index = index
    SEND_MSG(g_EventMascotSummon, sData)

def UnSummonMascot(self, index) -> None:
    sData: "SDboEventCommercialExtendCommand" = None
    sMascotData: "SDboEventMascotOperate" = None
    sData.eCommandType = eUNSUMMON_MASCOT
    sData.pData = sMascotData
    sMascotData.index = index

    SEND_MSG(g_EventCommercialExtendCommand, sData)

def MascotUnSummonRes(self, index) -> None:
    sData: "SDboEventMascotOperate" = None
    sData.index = index
    SEND_MSG(g_EventMascotUnSummon, sData)
def MascotUpdate(self, byIndex, byType, bySlot, bSuccess) -> None:
    sData: "SDboEventMascotUpdate" = None
    sData.byIndex = byIndex
    sData.byType = byType
    sData.bySlot = bySlot
    sData.bSuccess = bSuccess

    SEND_MSG(g_EventMascotUpdate, sData)

def DwcNotify(self, byType, hNpc, dwcTblidx, uiValue, bValue, pData) -> None:
    sData: "SDboEventDwcNotify" = None
    sData.byType = byType
    sData.hNpc = hNpc
    sData.dwcTblidx = dwcTblidx
    sData.uiValue = uiValue
    sData.bValue = bValue
    sData.pData = pData

    SEND_MSG(g_EventDwcNotify, sData)

def NpcReward(self, byType, pData, eventTblidx, charId, pwcName) -> None:
    sData: "SDboEventNpcReward" = None
    sData.byType = byType
    sData.pData = pData
    sData.eventTblidx = eventTblidx
    sData.charId = charId
    sData.pwcName = pwcName

    SEND_MSG(g_EventNpcReward, sData)
