# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatSender.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChatSender.cpp` (370 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChatSender import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ChatCommandTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSobActionSkill import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DumpCommand import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eSendWorkType(IntEnum):
        SEND_WORK_NORMAL = auto()
        SEND_WORK_PARTY_NOTIFY = auto()
        SEND_WORK_GUILD_NOTIFY = auto()


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pChatGui) -> "RwBool":
    NTL_FUNCTION( "CChatLog::Create" )

    m_pChatGui = pChatGui

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CChatLog::Destroy")

    UnregAllSocialAction()

    NTL_RETURNVOID()

def RegSocialAction(self, pSobActionSkill) -> "VOID":
    if not pSobActionSkill:
        DBO_FAIL("invalid sob pointer")
        return

    hSocialActionHandle = pSobActionSkill.GetSerialID()
    if m_mapSocialAction.find(hSocialActionHandle) != m_mapSocialAction.end():
        return

    pChatCommandTable = API_GetTableContainer().GetChatCommandTable()
    pActionSkillAttr = CNtlSobActionSkillAttr( pSobActionSkill.GetSobAttr() )
    if not pActionSkillAttr:
        DBO_FAIL("Not exist sob attr of handle : " << hSocialActionHandle )
        return

    pACTION_TBLDAT = sACTION_TBLDAT( pActionSkillAttr.GetActionSkillTbl() )
    if not pACTION_TBLDAT:
        DBO_FAIL("Not exist action table of sob handle : " << hSocialActionHandle )
        return

    if ACTION_TYPE_SOCIAL_ACTION != pACTION_TBLDAT.byAction_Type:
        return


    pSOCIAL_ACTION = NTL_NEW sSOCIAL_ACTION
    pSOCIAL_ACTION.pSobActionSkill = pSobActionSkill
    pSOCIAL_ACTION.pCHAT_COMMAND_TBLDAT = sCHAT_COMMAND_TBLDAT( pChatCommandTable.FindData( pACTION_TBLDAT.chat_Command_Index ) )

    if not pSOCIAL_ACTION.pCHAT_COMMAND_TBLDAT:
        DBO_FAIL("not exist chat command table of index : " << pACTION_TBLDAT.chat_Command_Index)
        NTL_DELETE(pSOCIAL_ACTION)
        return

    m_mapSocialAction[hSocialActionHandle] = pSOCIAL_ACTION

def UnregAllSocialAction(self) -> "VOID":
    it_SocialAction = m_mapSocialAction.begin()
    while True:  # was: for(; it_SocialAction != m_mapSocialAction.end() ; ++it_SocialAction)  TODO(snake): figure out what this loop does
        pSOCIAL_ACTION = it_SocialAction.second
        NTL_DELETE(pSOCIAL_ACTION)
    m_mapSocialAction.clear()

def InputText(self, pwcText) -> "VOID":
    if not pwcText:
        return

    if pwcText[0] == L'@':
        # server command
        GetDboGlobal().GetGamePacketGenerator().SendServerCommand( pwcText )
    elif not GetDumpCmdManager().Command( pwcText ):
        Process_Send( pwcText )

def Process_Send(self, pText) -> "VOID":
    if not pText:
        DBO_FAIL("Text pointer id NULL")
        return

    pChatPacketGenerator = CDboGlobal.GetInstance().GetChatPacketGenerator()
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return

    # 명령어 해석
    strParseText: "str" = None
    ePostType = m_pChatGui.GetChatType()
    bySendWorkType = SEND_WORK_NORMAL
    eChangedType = Process_Parsing( strParseText, pText, bySendWorkType )

    if eChangedType == CHAT_SHORTCUT:
        return

    # chat filter
    strFilterText = GetChattingFilter().Filtering( strParseText.c_str() )


    if eChangedType == INVALID_CHAT_TYPE:
        eChangedType = ePostType

    if strFilterText.empty():
        return


    match eChangedType:
        case CHAT_TYPE_GENERAL:
            pChatPacketGenerator.SendChatMsgSay( strFilterText.c_str() )
        break
        case CHAT_TYPE_TRADE:
            pChatPacketGenerator.SendChatMsgTrade(strFilterText.c_str())
        break
        case CHAT_TYPE_FIND_PARTY:
            pChatPacketGenerator.SendChatMsgFindParty(strFilterText.c_str())
        break
        case CHAT_TYPE_GUILD:
            if SEND_WORK_NORMAL == bySendWorkType:
                pChatPacketGenerator.SendChatMsgGuild( DBO_CHATTING_TYPE_GENERAL, strFilterText.c_str() )
            elif SEND_WORK_GUILD_NOTIFY == bySendWorkType:
                pChatPacketGenerator.SendChatMsgGuild( DBO_CHATTING_TYPE_GUILD_SCRAMBLE_NOTICE, strFilterText.c_str() )
        break
        case CHAT_TYPE_PARTY:
            if SEND_WORK_NORMAL == bySendWorkType:
                pChatPacketGenerator.SendChatMsgParty( DBO_CHATTING_TYPE_GENERAL, strFilterText.c_str() )
            elif SEND_WORK_PARTY_NOTIFY == bySendWorkType:
                pChatPacketGenerator.SendChatMsgParty( DBO_CHATTING_TYPE_PARTY_NOTICE, strFilterText.c_str() )
        break
        case CHAT_TYPE_WHISPER:
            pChatPacketGenerator.SendChatMsgWhisper(strFilterText.c_str(), m_pChatGui.GetLastSentWhisperName().c_str() )
        break
        case CHAT_TYPE_SHOUT:
            pChatPacketGenerator.SendChatMsgShout( strFilterText.c_str() )
        break
        case CHAT_TYPE_SYSTEM:
            CDboEventGenerator.SayMessage(CHAT_TYPE_SYSTEM, Logic_GetAvatarName(), strFilterText.size(), strFilterText.c_str(), Logic_GetAvatarHandle())
        break

    GetAlarmManager().ResetRepeatCheck()

def Process_Parsing(self, wstrOutputText, pInputText, bySendWorkType) -> "eChatType":
    if not pInputText:
        return INVALID_CHAT_TYPE

    if pInputText[0] != L'/':
        wstrOutputText = pInputText
        return INVALID_CHAT_TYPE


    wstrOriginal = pInputText

    # Social Action
    hHanle = GetSocialActionHandle(wstrOriginal)
    if hHanle != INVALID_SERIAL_ID:
        Logic_UseProc(hHanle)
        return CHAT_SHORTCUT

    # help
    elif HaveShortCut(wstrOutputText, wstrOriginal, "DST_CHAT_SHORT_CUT_HELP", ""):
        wstrOutputText = GetDisplayStringManager().GetString( "DST_CHAT_HELP_TEXT" )
        bySendWorkType = SEND_WORK_NORMAL
        return CHAT_TYPE_SYSTEM

    # party invite
    elif HaveShortCut(wstrOutputText, wstrOriginal, "", "DST_CHAT_SHORT_CUT_INVITE_PARTY"):
        if Logic_CanPartyInvite() == False:
            Logic_WarnningWorldConceptActionMessage(WORLD_CONCEPT_FIRST_GRADE)
        else:
            GetDboGlobal().GetGamePacketGenerator().SendPartyInvite_Name( wstrOutputText.c_str() )

        bySendWorkType = SEND_WORK_NORMAL

        return CHAT_SHORTCUT

    return INVALID_CHAT_TYPE

def HaveShortCut(self, wstrOutput, wstrOriginal, strShortcutStringIndex, strLocalShortcutStringIndex) -> "RwBool":
    pwcShortcut = None
    stringSize: "size_t" = None

    # English original instruction
    if strShortcutStringIndex != "":
        pwcShortcut = WCHAR( GetDisplayStringManager().GetString(strShortcutStringIndex) )
        if pwcShortcut:
            stringSize = wcslen(pwcShortcut)

            if stringSize > 0:
                # 소문자 비교
                if wstrOriginal.compare(0, stringSize, pwcShortcut) == 0:
                    wstrOutput = wstrOriginal.substr( stringSize, wstrOriginal.size() - 1 )
                    return True

                # 대문자 비교
                awcBuffer = L""
                swprintf_s(awcBuffer, 64, L"%s", pwcShortcut)
                wcsupr( awcBuffer )

                if wstrOriginal.compare(0, stringSize, awcBuffer) == 0:
                    wstrOutput = wstrOriginal.substr( stringSize, wstrOriginal.size() - 1 )
                    return True

    # Language-specific commands
    if strLocalShortcutStringIndex != "":
        pwcShortcut = WCHAR( GetDisplayStringManager().GetString(strLocalShortcutStringIndex) )
        if pwcShortcut:
            stringSize = wcslen(pwcShortcut)

            if stringSize > 0:
                if wstrOriginal.compare(0, stringSize, pwcShortcut) == 0:
                    wstrOutput = wstrOriginal.substr( stringSize, wstrOriginal.size() - 1 )
                    return True

    return False

def GetSocialActionHandle(self, wstrOriginal) -> "SERIAL_HANDLE":
    pChatCommandText = API_GetTableContainer().GetTextAllTable().GetChatCommandTbl()
    stringSize = wstrOriginal.length()
    wstrSocialActionCommand: "str" = None

    if stringSize <= 1:
        return INVALID_SERIAL_ID

    it_SocialAction = m_mapSocialAction.begin()
    while True:  # was: for(; it_SocialAction != m_mapSocialAction.end() ; ++it_SocialAction)  TODO(snake): figure out what this loop does
        pSOCIAL_ACTION = it_SocialAction.second
        pCHAT_COMMAND_TBLDAT = pSOCIAL_ACTION.pCHAT_COMMAND_TBLDAT

        for i in range(0, NTL_MAX_CHAT_COMMAND):
            if pCHAT_COMMAND_TBLDAT.aChat_Command[i] == INVALID_TBLIDX:
                continue

            wstrSocialActionCommand = pChatCommandText.GetText( pCHAT_COMMAND_TBLDAT.aChat_Command[i] )
            if wstrOriginal.compare(1, stringSize - 1, wstrSocialActionCommand.c_str() ) == 0:
                return pSOCIAL_ACTION.pSobActionSkill.GetSerialID()

    return INVALID_SERIAL_ID
