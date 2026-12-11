# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUMail.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUMail.cpp` (242 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUTMail.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		: 메일 관련 패킷 핸들
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)


# MailSystem
def PacketHandler_GUMailStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_START_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        CNtlSLEventGenerator.MailStart(pResult.hObject, pResult.bIsAway, False)
        # Mail의 경우 자체적인 Dialog 오픈 실패 상황 처리 알고리즘이 존재
        # CDboEventGenerator::DialogEvent( DIALOGEVENT_OPEN_FAIL_NPC_DIALOG, PLACE_NONE, PLACE_NONE, DIALOG_MAILSYSTEM );
        return

    CNtlSLEventGenerator.MailStart(pResult.hObject, pResult.bIsAway, True)

def PacketHandler_GUMailLoadInfo(pPacket) -> None:
    pResult = pPacket

    sMailProfile: "sMAIL_PROFILE" = None
    sMailProfile.mailID = pResult.sData.mailID
    sMailProfile.bIsRead = pResult.sData.bIsRead
    sMailProfile.bIsAccept = pResult.sData.bIsAccept
    sMailProfile.bIsLock = pResult.sData.bIsLock
    sMailProfile.byMailType = pResult.sData.byMailType
    sMailProfile.bySenderType = pResult.sData.bySenderType
    sMailProfile.dwZenny = pResult.sData.dwZenny
    sMailProfile.tCreateTime = pResult.sData.tCreateTime
    sMailProfile.endTime = pResult.sData.endTime

    memcpy(sMailProfile.sItemProfile, pResult.sData.sItemProfile, len(sITEM_PROFILE))
    wcscpy_s(sMailProfile.wszFromName, NTL_MAX_SIZE_CHAR_NAME + 1, pResult.sData.wszFromName)
    memset(sMailProfile.wszText, None, len(sMailProfile.wszText))
    memcpy_s(sMailProfile.wszText, len(sMailProfile.wszText), pResult.wszText, len(WCHAR) * pResult.byTextSize)

    CNtlSLEventGenerator.MailLoadInfo(sMailProfile)

def PacketHandler_GUMailLoadData(pPacket) -> None:
    pResult = pPacket

    sMailProfile: "sMAIL_PROFILE" = None
    sMailProfile.mailID = pResult.sData.mailID
    sMailProfile.bIsRead = pResult.sData.bIsRead
    sMailProfile.bIsAccept = pResult.sData.bIsAccept
    sMailProfile.bIsLock = pResult.sData.bIsLock
    sMailProfile.byMailType = pResult.sData.byMailType
    sMailProfile.bySenderType = pResult.sData.bySenderType
    sMailProfile.dwZenny = pResult.sData.dwZenny
    sMailProfile.tCreateTime = pResult.sData.tCreateTime
    sMailProfile.endTime = pResult.sData.endTime

    memcpy(sMailProfile.sItemProfile, pResult.sData.sItemProfile, len(sITEM_PROFILE))
    wcscpy_s(sMailProfile.wszFromName, NTL_MAX_SIZE_CHAR_NAME + 1, pResult.sData.wszFromName)
    memset(sMailProfile.wszText, None, len(sMailProfile.wszText))
    memcpy_s(sMailProfile.wszText, len(sMailProfile.wszText), pResult.wszText, len(WCHAR) * pResult.byTextSize)

    CNtlSLEventGenerator.MailLoadData(sMailProfile)

def PacketHandler_GUMailSendRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_SEND_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailSend(pResult.hObject, pResult.wszTargetName)

    Logic_PlayGUISound( GSD_SYSTEM_MAIL_SEND )

    # 메일 퀘스트
    CNtlSLEventGenerator.TSUseMail()

def PacketHandler_GUMailReadRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_READ_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    Logic_PlayGUISound( GSD_SYSTEM_NEW_MAIL_ALRAM )

    CNtlSLEventGenerator.MailRead(pResult.hObject, pResult.mailID, pResult.byRemainDay)

def PacketHandler_GUMailDelRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_DEL_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailDel(pResult.hObject, pResult.mailID)

def PacketHandler_GUMailReturnRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_RETURN_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailReturn(pResult.hObject, pResult.mailID)

def PacketHandler_GUMailReloadRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_RELOAD_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailReload(pResult.hObject, pResult.aMailID, pResult.byMailCount, pResult.byNormalCount, pResult.byManagerCount)

def PacketHandler_GUMailReloadNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.MailReloadNfy(pResult.aMailID, pResult.byMailCount, pResult.byNormalCount, pResult.byManagerCount)

def PacketHandler_GUMailLoadRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_LOAD_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailLoad(pResult.hObject)

def PacketHandler_GUMailItemReceiveRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_ITEM_RECEIVE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailItemReceive(pResult.hObject, pResult.mailID)

def PacketHandler_GUMailLockRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_LOCK_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailLock(pResult.hObject, pResult.mailID, pResult.bIsLock, pResult.endTime)

def PacketHandler_GUMailCloseNfy(pPacket) -> None:
    CNtlSLEventGenerator.MailCloseNfy()

def PacketHandler_GUMailMultiDelRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MAIL_MULTI_DEL_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.MailMultiDel( pResult.hObject, pResult.byCount, pResult.aMailID )
