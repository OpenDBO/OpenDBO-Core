# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLMailSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLMailSystem.cpp` (428 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

from NtlSLMailSystem import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_hObject(INVALID_SERIAL_ID)
    ,m_uiMailNum(0)
,m_bAway(False)
,m_uiNotify(MAILSYSTEM_NOTIFY_VALUE_NONE)
,m_bMailStart(None)
,m_uiMailCount(0)
,m_uiUnreadMailCountNormal(0)
,m_uiUnreadMailCountManager(0)
,m_uiOldUnreadMailCountNormal(0)
,m_uiOldUnreadMailCountManager(0)

def __del__(self):
    ClearMail()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlMailSystem::Create")

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    CheckMailSystemNotify(pAvatarInfo.byMailCount, pAvatarInfo.byUnreadMailCountNormal, pAvatarInfo.byUnreadMailCountManager)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlMailSystem::Destroy")

    ClearMail()

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlMailSystem::HandleEvents")

    if pMsg.Id == g_EventMailStart:
        pEvent = SNtlEventMailStart(pMsg.pData)

        m_bAway = pEvent.bIsAway
        m_bMailStart= True

        m_hObject = pEvent.hSerial
    elif pMsg.Id == g_EventMailLoadInfo:
        pEvent = SNtlEventMailLoadInfo(pMsg.pData)

        AddMail(pEvent.sMailProfile)
    elif pMsg.Id == g_EventMailLoadData:
        pEvent = SNtlEventMailLoadInfo(pMsg.pData)

        AddMail(pEvent.sMailProfile)
    elif pMsg.Id == g_EventMailRead:
        pEvent = SNtlEventMailRead(pMsg.pData)

        pMailProfile = GetMail(pEvent.mailID)
        if pMailProfile:
            if not pMailProfile.bIsRead:
                pMailProfile.bIsRead = True
                # pMailProfile->byExpired	= pEvent->uiExpiredDay;
                pMailProfile.endTime = pEvent.endTime

                if pMailProfile.bySenderType == eMAIL_SENDER_TYPE_SYSTEM or pMailProfile.bySenderType == eMAIL_SENDER_TYPE_GM or pMailProfile.bySenderType == eMAIL_SENDER_TYPE_QUEST:
                    m_uiUnreadMailCountManager -= 1
                    m_uiOldUnreadMailCountManager -= 1
                else:
                    m_uiUnreadMailCountNormal -= 1
                    m_uiOldUnreadMailCountNormal -= 1

                CheckMailSystemNotify(m_uiMailCount, m_uiUnreadMailCountNormal, m_uiUnreadMailCountManager)
        else:
            NTL_ASSERT(pMailProfile, "maildata is not a possibility of searching")

        m_hObject = pEvent.hSerialID
    elif pMsg.Id == g_EventMailDel:
        pEvent = SNtlEventMailDel(pMsg.pData)

        DelMail(pEvent.mailID)
        CheckMailSystemNotify(m_uiMailNum, m_uiUnreadMailCountNormal, m_uiUnreadMailCountManager)

        m_hObject = pEvent.hSerialID
    elif pMsg.Id == g_EventMailMultiDelRes:
        pResult = SNtlEventMailMultiDelRes(pMsg.pData)

        for i in range(0, pResult.byCount):
            DelMail( pResult.aMailID[i] )

        CheckMailSystemNotify( m_uiMailNum, m_uiUnreadMailCountNormal, m_uiUnreadMailCountManager )
        m_hObject = pResult.hObject
    elif pMsg.Id == g_EventMailReturn:
        pEvent = SNtlEventMailReturn(pMsg.pData)

        DelMail(pEvent.mailID)
        CheckMailSystemNotify(m_uiMailNum, m_uiUnreadMailCountNormal, m_uiUnreadMailCountManager)

        m_hObject = pEvent.hSerialID
    elif pMsg.Id == g_EventMailItemReceive:
        pEvent = SNtlEventMailItemReceive(pMsg.pData)

        pMailProfile = GetMail(pEvent.mailID)
        if pMailProfile:
            pMailProfile.bIsAccept = True
        else:
            NTL_ASSERT(pMailProfile, "maildata is not a possibility of searching")

        m_hObject = pEvent.hSerialID
    elif pMsg.Id == g_EventMailReload:
        pEvent = SNtlEventMailReload(pMsg.pData)

        ReloadMail(pEvent.uiMailCount, pEvent.pmailID)
        CheckMailSystemNotify(pEvent.uiMailCount, pEvent.uiUnreadMailCountNormal, pEvent.uiUnreadMailCountManager)

        m_hObject = pEvent.hSerialID
    elif pMsg.Id == g_EventMailReloadNfy:
        pEvent = SNtlEventMailReloadNfy(pMsg.pData)

        ReloadMail(pEvent.uiMailCount, pEvent.pmailID)
        CheckMailSystemNotify(pEvent.uiMailCount, pEvent.uiUnreadMailCountNormal, pEvent.uiUnreadMailCountManager)
    elif pMsg.Id == g_EventMailLoad:
        pEvent = SNtlEventMailLoad(pMsg.pData)

        m_hObject = pEvent.hSerialID
    elif pMsg.Id == g_EventMailLock:
        pEvent = SNtlEventMailLock(pMsg.pData)

        pMailProfile = GetMail(pEvent.mailID)
        if pMailProfile:
            pMailProfile.bIsLock = B2b(pEvent.bIsLock)
            # pMailProfile->byExpired	= pEvent->uiExpiredDay;
            pMailProfile.endTime = pEvent.endTime
        else:
            NTL_ASSERT(pMailProfile, "maildata is not a possibility of searching")

        m_hObject = pEvent.hSerialID
    elif pMsg.Id == g_EventCharAway:
        pEvent = SNtlEventCharAway(pMsg.pData)

        m_bAway = pEvent.bIsAway
    elif pMsg.Id == g_EventMailCloseNfy:
        m_hObject = INVALID_SERIAL_ID

    NTL_RETURNVOID()


def AddMail(self, pMailProfile) -> "RwUInt32":
    itMap = m_mapMailProfile.find(pMailProfile.mailID)
    NTL_ASSERT(itMap == m_mapMailProfile.end(), "map key was duplicated")
    pMailProfileNew = None
    if itMap == m_mapMailProfile.end():
        pMailProfileNew = NTL_NEW sMAIL_PROFILE()
        memcpy(pMailProfileNew, pMailProfile, len(sMAIL_PROFILE))

        m_mapMailProfile.insert(MAIL_PROFILE_MAP.value_type(pMailProfileNew.mailID, pMailProfileNew))
        m_vecMailID.push_back(pMailProfileNew.mailID)
    else:
        pMailProfileNew = itMap.second
        memcpy(pMailProfileNew, pMailProfile, len(sMAIL_PROFILE))

    #SortMail();
    return m_uiMailNum = m_mapMailProfile.size()

def DelMail(self, mailID) -> "RwUInt32":
    itMap = m_mapMailProfile.find(mailID)
    if itMap != m_mapMailProfile.end():
        pMailProfile = itMap.second

        NTL_DELETE(pMailProfile)
        m_mapMailProfile.erase(itMap)

    itVec = std.find(m_vecMailID.begin(), m_vecMailID.end(), mailID)
    if itVec != m_vecMailID.end():
        m_vecMailID.erase(itVec)

    return m_uiMailNum = m_mapMailProfile.size()

def ClearMail(self) -> None:
    for P in :iterator itMap = m_mapMailProfile.begin(); itMap != m_mapMailProfile.end(); itMap += 1:
        pMailProfile = itMap.second
        NTL_DELETE(pMailProfile)
    m_mapMailProfile.clear()
    m_vecMailID.clear()
    m_uiMailNum = 0

def ReloadMail(self, uiCount, pmailID) -> None:
    # MailStart를 한번이라도 했나 안했나 && 읽는 것이 가능한 상태인가 판단
    if not m_bMailStart:
        return

    if ( GetAbility() & MAILSYSTEM_ABILITY_READ ) == False:
        return

    uiIndex = 0
    while uiIndex < m_vecMailID.size():
        mailID = m_vecMailID.at(uiIndex)
        bCheck = False
        for i in range(0, uiCount):
            if pmailID[i] == mailID:
                bCheck = True
                break
        if bCheck:
            uiIndex += 1
        else:
            DelMail(mailID)

    # by daneos. Dont need to do this.

    # RwUInt8	uiCountNew = 0;
    # MAILID	aMailID[NTL_MAX_MAIL_SLOT_COUNT];
    #
    # for (int i = 0; i < uiCount; ++i)
    # {
    # MAIL_ID_VEC::iterator it = find(m_vecMailID.begin(), m_vecMailID.end(), pmailID[i]);
    # if (it == m_vecMailID.end())
    # {
    # aMailID[uiCountNew++] = pmailID[i];
    # }
    # }
    # if (uiCountNew > 0)
    # {
    # API_GetSLPacketGenerator()->SendMailLoadReq(m_hObject, uiCountNew, aMailID);
    # }

def GetMail(self, outMailProfile, mailID) -> "RwBool":
    pMailProfile = GetMail(mailID)
    if pMailProfile:
        memcpy(outMailProfile, pMailProfile, len(sMAIL_PROFILE))
        return True
    return False

def GetMail(self, outMailProfile, uiIndex, bReverse) -> "RwBool":
    if uiIndex < m_uiMailNum:
        mailID: "MAILID" = None
        if bReverse:
            mailID = m_vecMailID.at(m_uiMailNum - uiIndex - 1)
        else:
            mailID = m_vecMailID.at(uiIndex)

        return GetMail(outMailProfile, mailID)
    return False

def GetMail(self, mailID) -> "sMAIL_PROFILE":
    pMailProfile = None
    itMap = m_mapMailProfile.find(mailID)
    if itMap != m_mapMailProfile.end():
        pMailProfile = itMap.second
    return pMailProfile

def GetAbility(self) -> "RwUInt32":
    if m_hObject != INVALID_SERIAL_ID:
        return MAILSYSTEM_ABILITY_ALL

    return MAILSYSTEM_ABILITY_NONE

def SortMail(self) -> None:
    std.sort(m_vecMailID.begin(), m_vecMailID.end(), SortMailCompare)

def SortMailCompare(self, mailIDLeft, mailIDRight) -> "bool":
    return mailIDLeft < mailIDRight

def CheckMailSystemNotify(self, uiMailCount, uiUnreadMailCountNormal, uiUnreadMailCountManager) -> None:
    uiNotify = MAILSYSTEM_NOTIFY_VALUE_NONE

    m_uiMailCount = uiMailCount  # 서버에 있는 총 메일 갯수
    m_uiUnreadMailCountNormal = uiUnreadMailCountNormal  # 읽지 않은 일반 메일
    m_uiUnreadMailCountManager = uiUnreadMailCountManager  # 읽지 않은 시스템 메일( 시스템에서 자동으로 보내는 메일 )

    # 메일 발송
    if m_uiMailCount == NTL_MAX_MAIL_SLOT_COUNT:
        uiNotify |= MAILSYSTEM_NOTIFY_VALUE_MAIL_FULL
    if m_uiUnreadMailCountNormal > 0:
        uiNotify |= MAILSYSTEM_NOTIFY_VALUE_MAIL_NORMAL

    if m_uiUnreadMailCountManager > 0:
        uiNotify |= MAILSYSTEM_NOTIFY_VALUE_MAIL_MANAGER

    m_uiNotify = uiNotify
    CNtlSLEventGenerator.MailSystemNfy(MAILSYSTEM_NOTIFY_TYPE_NONE, uiNotify)

    # 새로운 메일이 갱신되었는지 확인
    bNewMail = False
    if m_uiUnreadMailCountNormal > m_uiOldUnreadMailCountNormal:
        m_uiOldUnreadMailCountNormal = m_uiUnreadMailCountNormal
        bNewMail = True

    if m_uiUnreadMailCountManager > m_uiOldUnreadMailCountManager:
        m_uiOldUnreadMailCountManager = m_uiUnreadMailCountManager
        bNewMail = True

    if bNewMail:
        CNtlSLEventGenerator.MailSystemNfy(MAILSYSTEM_NOTIFY_TYPE_NEWMAIL, uiNotify)
