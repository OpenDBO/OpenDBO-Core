# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatReceiver.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChatReceiver.cpp` (570 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChatReceiver import *  # noqa: F403 (it is fine)

# core

# simulation
from SkillTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

# dbo
from DboEventGenerator import *  # noqa: F403 (it is fine)
from ChatDisplayGui import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)



def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pChatGui) -> "RwBool":
    NTL_FUNCTION( "CChatReceiver::Create" )

    m_pChatGui = pChatGui

    LinkMsg(g_EventSayMessage)
    LinkMsg(g_EventDiceResultShow)
    LinkMsg(g_EventSkillInfoText)
    LinkMsg(g_EventSobBattleNotification)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CChatReceiver::Destroy")


    it_chatLog = m_listChatLog.begin()
    while True:  # was: for(; it_chatLog != m_listChatLog.end() ; ++it_chatLog)  TODO(snake): figure out what this loop does
        pChatLog = *it_chatLog
        NTL_DELETE(pChatLog)
    m_listChatLog.clear()

    m_listNotify.clear()


    UnLinkMsg(g_EventSayMessage)
    UnLinkMsg(g_EventDiceResultShow)
    UnLinkMsg(g_EventSkillInfoText)
    UnLinkMsg(g_EventSobBattleNotification)

    NTL_RETURNVOID()

def Begin(self) -> "ITER_CHATLOG":
    return m_listChatLog.begin()

def End(self) -> "ITER_CHATLOG":
    return m_listChatLog.end()

def RegisterNotify(self, pDisplayDialog) -> "VOID":
    m_listNotify.push_back(pDisplayDialog)

def UnregisterNotify(self, pDisplayDialog) -> "VOID":
    it_notify = m_listNotify.begin()
    while True:  # was: for(; it_notify != m_listNotify.end() ; ++it_notify)  TODO(snake): figure out what this loop does
        pRegDisplayGui = *it_notify

        if pRegDisplayGui == pDisplayDialog:
            m_listNotify.erase(it_notify)
            return

def Chatlog_Save(self, byType, pText) -> "VOID":
    if m_listChatLog.size() > CHAT_DISP_MAX_LINE:
        it_chatLog = m_listChatLog.begin()
        pDelChatLog = *it_chatLog

        NTL_DELETE(pDelChatLog)
        m_listChatLog.erase(it_chatLog)

    pNewChatLog = NTL_NEW sChatLog
    pNewChatLog.wstrString = pText
    pNewChatLog.byChatType = byType

    m_listChatLog.push_back(pNewChatLog)

def Chatlog_Notify(self, byType, pwcText) -> "VOID":
    it_notify = m_listNotify.begin()
    while True:  # was: for(; it_notify != m_listNotify.end() ; ++it_notify)  TODO(snake): figure out what this loop does
        pChatDisplayGui = *it_notify
        pChatDisplayGui.AddText(byType, pwcText)

def Chatlog_Notify(self, byType, pwcText, uiColor) -> "VOID":
    it_notify = m_listNotify.begin()
    while True:  # was: for(; it_notify != m_listNotify.end(); ++it_notify)  TODO(snake): figure out what this loop does
        pChatDisplayGui = *it_notify
        pChatDisplayGui.AddText(byType, pwcText, uiColor)

def GetMsgTypeString(self, byMsgType, byChannelID) -> "WCHAR":
    match byMsgType:
        case CHAT_TYPE_TRADE:
            wchBuffer = [None] * 128  # was WCHAR[128]

            swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, GetDisplayStringManager().GetString("DST_CHAT_MODE_TRADE_EXTEND"), GetChannelString(byChannelID))

            return wchBuffer
        break
        case CHAT_TYPE_FIND_PARTY:
            wchBuffer = [None] * 128  # was WCHAR[128]

            swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, GetDisplayStringManager().GetString("DST_CHAT_MODE_FIND_PARTY_EXTEND"), GetChannelString(byChannelID))

            return wchBuffer
        break
        case CHAT_TYPE_GUILD:
            return GetDisplayStringManager().GetString("DST_CHAT_MODE_GUILD")
        break
        case CHAT_TYPE_PARTY:
            return GetDisplayStringManager().GetString("DST_CHAT_MODE_PARTY")
        break
        case CHAT_TYPE_WHISPER:
            return GetDisplayStringManager().GetString("DST_CHAT_MODE_WHISPER")
        break
        case CHAT_TYPE_SHOUT:
            return GetDisplayStringManager().GetString("DST_CHAT_MODE_SHOUT")
        break

        case _:
            break

    return None

def GetChannelString(self, byChannelID) -> "WCHAR":
    wchBuffer = [None] * 128  # was WCHAR[128]

    swprintf_s(wchBuffer, 64, L"%s %d", GetDisplayStringManager().GetString("DST_LOBBY_CHANNEL"), byChannelID)

    return wchBuffer

def BattleNotification(self, msg) -> None:
    pData = msg.pData

    pActor = CNtlSobActor(GetNtlSobManager().GetSobObject(pData.hSerialId))  # caster handle
    if pActor == None:
        return

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pAttData = pBeData.GetAttackData()
    if pAttData.GetAttackStuffCount() <= 0:
        return

    # tw: a skill writes a line per target with the damage the skill did to it
    iCount = 1
    if pAttData.GetAttackStuff(0).uiType.bitLogic == NTL_ATTACK_LOGIC_SKILL:
        iCount = pAttData.GetAttackStuffCount()

    for i in range(0, iCount):
        BattleNotificationTarget(pActor, pAttData.GetAttackStuff(i))

def GetSkillName(self, uiSkillTblidx) -> "str":
    wstrName: "str" = None

    pSkillTbldat = sSKILL_TBLDAT(API_GetTableContainer().GetSkillTable().FindData(uiSkillTblidx))
    if pSkillTbldat:
        API_GetTableContainer().GetTextAllTable().GetSkillTbl().GetText(pSkillTbldat.Skill_Name, wstrName)

    return wstrName

def BattleNotificationTarget(self, pActor, pAttStuff) -> None:
    hAttacker = pActor.GetSerialID()

    bIsViewer = (hAttacker != Logic_GetAvatarHandle()) and (pAttStuff.hDefenderSerialId != Logic_GetAvatarHandle())  # somone who is viewing the fight
    #
    # Only show message if
    # - We are attacker or defender
    # - We have attacker or defender as target

    if bIsViewer and (hAttacker != Logic_GetAvatarTargetHandle() and pAttStuff.hDefenderSerialId != Logic_GetAvatarTargetHandle()):  # check if viewer & check if viewer has someone as target
        return

    bIsAvatarAttacker = pAttStuff.hAttackerSerialId == Logic_GetAvatarHandle()
    bViewAttacker = False

    pwchAttackerName = Logic_GetName(pActor)
    pwchTargetName = None

    pActorTarget = CNtlSobActor(GetNtlSobManager().GetSobObject(pAttStuff.hDefenderSerialId))  # target actor can be null
    if pActorTarget:
        pwchTargetName = Logic_GetName(pActorTarget)

    buf = [ 0, ]
    uiColor = INFOCOLOR_3

    if bIsViewer and pAttStuff.hAttackerSerialId == Logic_GetAvatarTargetHandle():
        bViewAttacker = True

    match pAttStuff.uiType.bitResult:
        case NTL_ATTACK_RESULT_SUCCESS:
            if bIsAvatarAttacker or bViewAttacker:
                uiColor = INFOCOLOR_13
            else:
                uiColor = INFOCOLOR_5

            if pAttStuff.uiType.bitLogic == NTL_ATTACK_LOGIC_SKILL:
                # tw: "<skill> - <target>  does N damage." for the own attack, "<target> received <skill> from <attacker>,  does N damage." else
                if pAttStuff.sDamage.iDamage <= 0 or pwchTargetName == None:
                    return

                # the pieces are combined, so they truncate instead of failing on a long name
                wstrSkill = GetSkillName(pAttStuff.uiAttrLogicTblId)

                awcDamage = [None] * 128  # was WCHAR[128]
                _snwprintf_s(awcDamage, _TRUNCATE, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ATTACKDAMAGE"), pAttStuff.sDamage.iDamage)

                awcLine = [None] * 256  # was WCHAR[256]
                if bIsAvatarAttacker or bViewAttacker:
                    _snwprintf_s(awcLine, _TRUNCATE, GetDisplayStringManager().GetString("DST_SYSTEMMSG_AVATAR"), wstrSkill.c_str(), pwchTargetName, awcDamage)
                else:
                    _snwprintf_s(awcLine, _TRUNCATE, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ENEMY"), pwchTargetName, wstrSkill.c_str(), pwchAttackerName)
                    wcsncat_s(awcLine, awcDamage, _TRUNCATE)

                if pAttStuff.uiType.bitCritical == NTL_ATTACK_ATTR_CRITICAL:
                    _snwprintf_s(buf, _TRUNCATE, GetDisplayStringManager().GetString("DST_SYSTEMMSG_CRITICAL_SKILLATTACK"), awcLine)
                else:
                    wcsncpy_s(buf, awcLine, _TRUNCATE)
            elif pAttStuff.uiType.bitCritical == NTL_ATTACK_ATTR_CRITICAL:
                if bIsAvatarAttacker or bViewAttacker:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_CRITICAL_ATTACK_ATTACKER"), pwchTargetName, pAttStuff.sDamage.iDamage)
                else:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_CRITICAL_ATTACK_DEFENDER"), pwchAttackerName, pAttStuff.sDamage.iDamage)
            else:
                if bIsAvatarAttacker or bViewAttacker:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_NORMAL_ATTACK_ATTACKER"), pwchTargetName, pAttStuff.sDamage.iDamage)
                else:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_NORMAL_ATTACK_DEFENDER"), pwchAttackerName, pAttStuff.sDamage.iDamage)

            Chatlog_Save(CHAT_TYPE_SYSTEM, buf)
            Chatlog_Notify(CHAT_TYPE_SYSTEM, buf, uiColor)
        break
        case NTL_ATTACK_RESULT_BLOCK:
            if bIsAvatarAttacker or bViewAttacker:
                uiColor = INFOCOLOR_5
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_BLOCK_ATTACK_ATTACKER"), pwchTargetName)
            else:
                uiColor = INFOCOLOR_13
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_BLOCK_ATTACK_DEFENDER"), pwchAttackerName)

            Chatlog_Save(CHAT_TYPE_SYSTEM, buf)
            Chatlog_Notify(CHAT_TYPE_SYSTEM, buf, uiColor)
        break
        case NTL_ATTACK_RESULT_DODGE:
            if bIsAvatarAttacker or bViewAttacker:
                uiColor = INFOCOLOR_5
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_DODGE_ATTACK_ATTACKER"), pwchTargetName)
            else:
                uiColor = INFOCOLOR_13
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_DODGE_ATTACK_DEFENDER"), pwchAttackerName)

            Chatlog_Save(CHAT_TYPE_SYSTEM, buf)
            Chatlog_Notify(CHAT_TYPE_SYSTEM, buf, uiColor)
        break
        case NTL_ATTACK_RESULT_KNOCKDOWN:
            if bIsAvatarAttacker or bViewAttacker:
                uiColor = INFOCOLOR_5
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_KNOCKDOWN_ATTACKER"), pwchTargetName)
            else:
                uiColor = INFOCOLOR_13
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_KNOCKDOWN_DEFENDER"), pwchTargetName, pwchAttackerName)

            Chatlog_Save(CHAT_TYPE_SYSTEM, buf)
            Chatlog_Notify(CHAT_TYPE_SYSTEM, buf, uiColor)
        break
        case NTL_ATTACK_RESULT_SLIDING:
            if bIsAvatarAttacker or bViewAttacker:
                uiColor = INFOCOLOR_5
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SLIDING_ATTACKER"), pwchTargetName)
            else:
                uiColor = INFOCOLOR_13
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SLIDING_DEFENDER"), pwchTargetName, pwchAttackerName)

            Chatlog_Save(CHAT_TYPE_SYSTEM, buf)
            Chatlog_Notify(CHAT_TYPE_SYSTEM, buf, uiColor)
        break
        case NTL_ATTACK_RESULT_HEALING:
            pass  # TODO(snake): port the rest of this

        break
        case NTL_ATTACK_RESULT_BUFF:
            pass  # TODO(snake): port the rest of this

        break
        case NTL_ATTACK_RESULT_STEAL:
            pass  # TODO(snake): port the rest of this

        break
        case NTL_ATTACK_RESULT_IMMUNE:
            pass  # TODO(snake): port the rest of this

        break
        case NTL_ATTACK_RESULT_RESIST:
            if bIsAvatarAttacker or bViewAttacker:
                uiColor = INFOCOLOR_5
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_RESISTED_ATTACK_ATTACKER"), pwchTargetName)
            else:
                uiColor = INFOCOLOR_13
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_RESISTED_ATTACK_DEFENDER"), pwchAttackerName)

            Chatlog_Save(CHAT_TYPE_SYSTEM, buf)
            Chatlog_Notify(CHAT_TYPE_SYSTEM, buf, uiColor)
        break

        case _:
            DBO_WARNING_MESSAGE("Unknown bitResult: " << pAttStuff.uiType.bitResult)
            break

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CChatReceiver::HandleEvents")

    wchBuffer = [None] * CHAT_MSG_BUFFER_LEN  # was WCHAR[CHAT_MSG_BUFFER_LEN]

    if msg.Id == g_EventSayMessage:
        pSayMessage = SDboEventSayMessage( msg.pData )

        memset( wchBuffer, 0, len( wchBuffer ) )

        bBalloon = False
        wchMsgType = GetMsgTypeString(pSayMessage.byMsgType, pSayMessage.byChannel)

        if pSayMessage.byMsgType == CHAT_TYPE_SYSTEM:
            swprintf_s( wchBuffer, CHAT_MSG_BUFFER_LEN, L"%s", pSayMessage.wchMessage )
        elif not wchMsgType:  # "all" message
            swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, L"%s: %s", pSayMessage.wchUserName, pSayMessage.wchMessage)
            bBalloon = True
        elif pSayMessage.byMsgType == CHAT_TYPE_WHISPER:
            if pSayMessage.uiSerial == 1:  # me -> other
                swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, GetDisplayStringManager().GetString("DST_CHAT_TYPE_WHISPER_TARGET"), wchMsgType, pSayMessage.wchUserName, pSayMessage.wchMessage)
            else:  # other -> me
                swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, GetDisplayStringManager().GetString("DST_CHAT_TYPE_WHISPER_AVATER"), wchMsgType, pSayMessage.wchUserName, pSayMessage.wchMessage)

                # remember who last msg me
                m_pChatGui.SetLastRecieveWhisperName(pSayMessage.wchUserName)
        elif pSayMessage.byMsgType == CHAT_TYPE_TRADE or pSayMessage.byMsgType == CHAT_TYPE_FIND_PARTY:
            bBalloon = False
            swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, GetDisplayStringManager().GetString("DST_CHAT_TYPE_GENERAL"), wchMsgType, pSayMessage.wchUserName, pSayMessage.wchMessage)
        else:
            bBalloon = True
            swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, GetDisplayStringManager().GetString("DST_CHAT_TYPE_GENERAL"), wchMsgType, pSayMessage.wchUserName, pSayMessage.wchMessage)

        if bBalloon:
            # Boost speech bubbles
            if pSayMessage.uiSerial != INVALID_SERIAL_ID:
                if Logic_GetAvatarHandle() == pSayMessage.uiSerial:
                    GetBalloonManager().AddAvatarBalloon(pSayMessage.wchMessage, pSayMessage.byMsgType == CHAT_TYPE_PARTY ? True:False)
                else:
                    pObject = GetNtlSobManager().GetSobObject(pSayMessage.uiSerial)
                    if pObject:
                        GetBalloonManager().AddPlayerBalloon(pObject, pSayMessage.wchMessage, pSayMessage.byMsgType == CHAT_TYPE_PARTY ? True : False)

        Chatlog_Save(pSayMessage.byMsgType, wchBuffer)
        Chatlog_Notify(pSayMessage.byMsgType, wchBuffer)

        if pSayMessage.uiSerial != Logic_GetAvatarHandle() and _wcsicmp(pSayMessage.wchUserName, Logic_GetAvatarName()) != 0:
            Logic_NameNotify(wchBuffer)
    elif msg.Id == g_EventDiceResultShow:
        pEvent = SDboEventDiceResultShow( msg.pData )

        match pEvent.byWorkID:
            case DICE_WORKD_ID_ACTION:
                pSobPlayer = CNtlSobPlayer( GetNtlSobManager().GetSobObject(pEvent.hHandle) )
                if not pSobPlayer:
                    NTL_RETURNVOID()

                pSobPlayerAttr = CNtlSobPlayerAttr( pSobPlayer.GetSobAttr() )

                memset( wchBuffer, 0, len( wchBuffer ) )
                swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, L"%s : %d", pSobPlayerAttr.GetName(), pEvent.byResultNum)

                Chatlog_Save(CHAT_TYPE_GENERAL, wchBuffer)
                Chatlog_Notify(CHAT_TYPE_GENERAL, wchBuffer)
                break
            case DICE_WORKD_ID_PARTY_INVEN_DICE:
                pParty = GetNtlSLGlobal().GetSobAvatar().GetParty()
                pMember = sPartyMember( pParty.GetMemberbyKey(pEvent.hHandle) )
                if not pMember:
                    DBO_FAIL("Not exist party member of handle : " << pEvent.hHandle)
                    NTL_RETURNVOID()

                memset( wchBuffer, 0, len( wchBuffer ) )
                swprintf_s(wchBuffer, CHAT_MSG_BUFFER_LEN, L"%s : %d", pMember.wszMemberName, pEvent.byResultNum)

                Chatlog_Save(CHAT_TYPE_PARTY, wchBuffer)
                Chatlog_Notify(CHAT_TYPE_PARTY, wchBuffer)

                break
            case DICE_WORKD_ID_BUDOKAI_TENKAICHI_SELECT_WINNER:
                # peessi : The results of the first ball are shown separately on a team basis.
                break
            case _:
                DBO_FAIL("Invalid dice work ID : " << pEvent.byWorkID)
                NTL_RETURNVOID()
    elif msg.Id == g_EventSkillInfoText:
        pEvent = SNtlEventSobSkillInfoText(msg.pData)

        Chatlog_Save(pEvent.byMsgType, pEvent.wchMsg)
        Chatlog_Notify(pEvent.byMsgType, pEvent.wchMsg, pEvent.uiColor)
    elif msg.Id == g_EventSobBattleNotification:
        BattleNotification(msg)

    NTL_RETURNVOID()
