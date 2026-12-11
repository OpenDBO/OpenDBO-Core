# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/AlarmManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/AlarmManager.cpp` (1066 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from NtlStage import *  # noqa: F403 (it is fine)
from StageManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from MsgBoxGui import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DumpCommand import *  # noqa: F403 (it is fine)
from NtlTokenizer import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


def __init__(self, arg1):
    ResetRepeatCheck()

def GetInstance(self, arg1) -> "CAlarmManager":
    intance: "CAlarmManager" = None
    return &intance

def ResetRepeatCheck(self, arg1) -> "VOID":
    m_RepeatMessageCheck.strLastChatMessageID = ""
    m_RepeatMessageCheck.nLastChatMessageType = -1
    m_RepeatMessageCheck.nRepeatCount = 0

def AlarmMessage(self, string, bServerSync=False */, pExData=None */, fShowTime=0.0 */, nUknown=0*/, nUknown2=0*/) -> "VOID":
    szText = GetDisplayStringManager().GetString(string, (CDisplayStringManager.EDispType)bServerSync )

    if szText and wcslen( szText ) != 0:
        AlarmProcess( szText, string, bServerSync, pExData, fShowTime )
    else:
        DBO_WARNING_MESSAGE("Couldnt find text for key: " << string.c_str())
    #else if (/*sub_44B700()*/) // always return 0 ...
    #{
    #	v9 = GetACP();
    #	MultiByteToWideChar(v9, 0, lpMultiByteStr, -1, &WideCharStr, 1024);
    #	sub_EFB2C0(a7, a4, (int)lpMultiByteStr, (int)&v12, 0x400u, (int)&off_119E2B8, a3, &WideCharStr);
    #	CDboEventGenerator::MsgBoxShow((int)lpMultiByteStr, (int)&v12, 0, a5, a4, a6, a7, 0);
    #}

def AlarmMessage(self, szText, uType=ALARM_TYPE_CHAT_WARN */, strKey=None*/, bPopup=True */, bHasInput=False*/, fShowTime=0.0 */, pExData=None */, plistCustomBtn=None */) -> "VOID":
    if uType & ALARM_TYPE_CHAT_WARN:
        nLength = wcslen( szText )
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, SENDERNAME_SYSTEM, nLength, szText )

    if uType & ALARM_TYPE_MSGBOX:
        CDboEventGenerator.MsgBoxShow(strKey, szText, bPopup, bHasInput, fShowTime, pExData, plistCustomBtn)

    if uType & ALARM_ACTION_NOTIFY:
        CDboEventGenerator.NotifyMessage(SDboEventNotify.ACTION, szText)

    if uType & ALARM_TIMEFIXED_NOTIFY:
        pass  # TODO(snake): port the rest of this
        # TO DO ( WATCH void __stdcall sub_DB6CE0 )
        #	CDboEventGenerator::NotifyMessage(SDboEventNotify::ACTION, szText);

    if uType & ALARM_TYPE_LOG:
        pass  # TODO(snake): port the rest of this
        # TO DO (WATCH void __stdcall sub_DB6CE0 )
        #	CDboEventGenerator::NotifyMessage(SDboEventNotify::ACTION, szText);

def FormattedAlarmMessage(self, string, bServerSync, pExData, *args) -> "VOID":
    args: "va_list" = None
    va_start( args, pExData )
    vFormattedAlarmMessage(string, bServerSync, 0.0, pExData, args )
    va_end( args )

def vFormattedAlarmMessage(self, string, bServerSync, pExData, ArgList) -> "VOID":
    vFormattedAlarmMessage(string, bServerSync, 0.0, pExData, ArgList )

def FormattedAlarmMessage(self, string, bServerSync, fShowTime, pExData, *args) -> "VOID":
    args: "va_list" = None
    va_start( args, pExData )
    vFormattedAlarmMessage(string, bServerSync, fShowTime, pExData, args )
    va_end( args )

def vFormattedAlarmMessage(self, string, bServerSync, fShowTime, pExData, ArgList) -> "VOID":
    formattedText = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    szText = GetDisplayStringManager().GetString(string, bServerSync )

    if not szText or wcslen( szText ) == 0:
        if Logic_IsUIDevInfoVisible():
            pass  # TODO(snake): port the rest of this
            #swprintf_s( formattedText, GUI_TEXT_BUFFER_SIZE, L"Client %s(stringID) is not exist", string.c_str());

            #CDboEventGenerator::MsgBoxShow( formattedText, MBW_NONE, MBTF_OK );

        return

    vswprintf_s( formattedText, GUI_TEXT_BUFFER_SIZE, szText, ArgList )

    AlarmProcess( formattedText, string, bServerSync, pExData, fShowTime )

def FormattedAlarmMessage(self, szText, *args) -> "VOID":
    args: "va_list" = None
    va_start( args, szText )
    vFormattedAlarmMessage( szText, args )
    va_end( args )

def vFormattedAlarmMessage(self, szText, ArgList) -> "VOID":
    formattedText = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    vswprintf_s( formattedText, GUI_TEXT_BUFFER_SIZE, szText, ArgList )

    nLength = wcslen( formattedText )
    CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, SENDERNAME_SYSTEM, nLength, formattedText )

def UpdateAlarmMessage(self, string, bServerSync, pExData) -> "VOID":
    szText = GetDisplayStringManager().GetString(string, (CDisplayStringManager.EDispType)bServerSync )

    if not szText or wcslen( szText ) == 0:


        return

    AlarmProcess( szText, string, bServerSync, pExData, 0.0, True )

def UpdateAlarmMessage(self, text, strKey, bServerSync, pExData) -> "VOID":
    return VOID()

def UpdateFormattedAlarmMessage(self, string, bServerSync, pExData, *args) -> "VOID":
    args: "va_list" = None
    va_start( args, pExData )
    UpdatevFormattedAlarmMessage(string, bServerSync, pExData, args )
    va_end( args )

def UpdatevFormattedAlarmMessage(self, string, bServerSync, pExData, ArgList) -> "VOID":
    formattedText = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    szText = GetDisplayStringManager().GetString(string, bServerSync )

    if not szText or wcslen( szText ) == 0:
        return

    vswprintf_s( formattedText, GUI_TEXT_BUFFER_SIZE, szText, ArgList )

    AlarmProcess( formattedText, string, bServerSync, pExData, 0.0, True )

def AlarmProcess(self, pAlarmMsg, strKey, bServerSync, pExData, fShowTime, bMsgBoxUpdate=False */) -> "VOID":
    it: "dict.iterator" = None

    sAlarmItem: "sALARMITEM" = None

    if bServerSync:
        it = m_mapServerAlarm.find(strKey)
        if it != m_mapServerAlarm.end():
            sAlarmItem = (*it).second
    else:
        it = m_mapClientAlarm.find(strKey)
        if it != m_mapClientAlarm.end():
            sAlarmItem = (*it).second

    if bMsgBoxUpdate and not ( sAlarmItem.uType & ALARM_TYPE_MSGBOX or sAlarmItem.uType & ALARM_TYPE_LOBBY_MSGBOX ):
        return

    if RepeatCheck( (CAlarmManager.eALARMTYPE)sAlarmItem.uType, strKey, bServerSync ):
        return

    if fShowTime > 0.0:
        sAlarmItem.fMsgBoxShowTime = fShowTime

    if sAlarmItem.uType & ALARM_TYPE_CHAT_WARN:
        nLength = wcslen( pAlarmMsg )
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, SENDERNAME_SYSTEM, nLength, pAlarmMsg )

    if sAlarmItem.uType & ALARM_ACTION_NOTIFY:
        CDboEventGenerator.NotifyMessage(SDboEventNotify.ACTION, pAlarmMsg)

    if sAlarmItem.uType & ALARM_TIMEFIXED_NOTIFY:
        CDboEventGenerator.TimeFixedNotifyMessage(True, strKey, pAlarmMsg)

    if sAlarmItem.uType & ALARM_TYPE_LOG:
        pass  # TODO(snake): port the rest of this


    if sAlarmItem.uType & ALARM_TYPE_CHAT_NOTICE:
        nLength = wcslen( pAlarmMsg )
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, SENDERNAME_NOTICE, nLength, pAlarmMsg )

    if sAlarmItem.uType & ALARM_TYPE_MSGBOX:
        CDboEventGenerator.MsgBoxShow(strKey.c_str(), pAlarmMsg, sAlarmItem.bMsgBoxPopup, sAlarmItem.bHasInput, sAlarmItem.fMsgBoxShowTime, pExData, sAlarmItem.listCustomBtn, sAlarmItem.nUnknown4, bMsgBoxUpdate )

def RepeatCheck(self, eAlarmType, string, bServerSync) -> "RwBool":
    if eAlarmType & ( ALARM_TYPE_LOBBY_MSGBOX | ALARM_TYPE_MSGBOX | ALARM_TIMEFIXED_NOTIFY | ALARM_ACTION_NOTIFY ):
        return False

    if m_RepeatMessageCheck.strLastChatMessageID == string and m_RepeatMessageCheck.nLastChatMessageType == bServerSync:
        m_RepeatMessageCheck += 1.nRepeatCount

        if m_RepeatMessageCheck.nRepeatCount > 3:
            return True
        else:
            return False
    else:
        m_RepeatMessageCheck.nRepeatCount = 0

        return False

    m_RepeatMessageCheck.nLastChatMessageType = bServerSync
    m_RepeatMessageCheck.strLastChatMessageID = string

#RwBool CAlarmManager::ParseData( const CDisplayParser& dispParser, std::string strFilename, RwBool bServer )
#{
#CallTokenPack fnTokenPack = NULL;

#if( GetNtlResourcePackManager()->GetActiveFlags() & NTL_PACK_TYPE_FLAG_LANGUAGE )
#	fnTokenPack = LanguagePackLoad;

#CNtlTokenizer lexer( strFilename, fnTokenPack );

#if( !lexer.IsSuccess() )
#	return FALSE;

#enum EParseState
#{
#	PARSE_STATE_ALARM_ID,
#	PARSE_STATE_ALARM_TYPE,
#	PARSE_STATE_MSGBOX_WORKID,
#	PARSE_STATE_MSGBOX_STYLE,
#	PARSE_STATE_MSGBOX_POPUP,
#	PARSE_STATE_MSGBOX_TIME,
#	PARSE_STATE_MSGBOX_DUPLICATE,
#	PARSE_STATE_MSGBOX_CUSTOM_BTN_STRING,
#	PARSE_STATE_MSGBOX_CUSTOM_BTN_WORKID,
#};

#EParseState eState = PARSE_STATE_ALARM_ID;
#const CDisplayParser::MapDefOption& mapDefOption = dispParser.GetDefOptions();
#CDisplayParser::MapDefOption::const_iterator DefIt;
#std::map<std::string,RwInt32>::const_iterator WorkIt;

#std::string strStringID;
#RwBool bReadData = TRUE;
#RwBool bInsertData = FALSE;
#sALARMITEM stAlarmItem;
#sMsgBoxCustomBtn stCustomBtn;

#while( TRUE )
#{
#	const std::string& token = lexer.PeekNextToken();

#	if( token.empty() )
#		break;

#	switch( eState )
#	{
#	case PARSE_STATE_ALARM_ID:
#		{
#			if( token == "=" )
#			{
#				if( strStringID.empty() )
#				{
#					ErrorMessage( strStringID.c_str(), "ALARM_ID is invalid" );
#					return FALSE;
#				}

#				eState = PARSE_STATE_ALARM_TYPE;
#				bReadData = TRUE;
#			}
#			else if( token == "," || token == ";" )
#			{
#				ErrorMessage( strStringID.c_str(), "ALARM_ID has Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				strStringID = token;
#			}
#		}
#		break;
#	case PARSE_STATE_ALARM_TYPE:
#		{
#			if( token == "," )
#			{
#				eState = PARSE_STATE_MSGBOX_WORKID;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "ALARM_TYPE Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					stAlarmItem.uType = (RwUInt32)( atoi( token.c_str() ) );
#					bReadData = FALSE;

#					if( stAlarmItem.uType & ALARM_TYPE_LOBBY_MSGBOX && stAlarmItem.uType & ALARM_TYPE_MSGBOX )
#					{
#						ErrorMessage( strStringID.c_str(), "Msgbox Type can't duplicated" );
#						return FALSE;
#					}
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "ALARM_TYPE value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	case PARSE_STATE_MSGBOX_WORKID:
#		{
#			if( token == "," )
#			{
#				eState = PARSE_STATE_MSGBOX_STYLE;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "MSGBOX_WORKID Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					std::map<std::string,RwInt32>::iterator iter;
#					iter = m_mapWorkID.find( token );

#					if( iter == m_mapWorkID.end() )
#					{
#						ErrorMessage( strStringID.c_str(), "MSGBOX_WORKID is Invalid" );
#						return FALSE;
#					}

#					stAlarmItem.uWorkID = (RwUInt32)( (*iter).second );
#					bReadData = FALSE;
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "MSGBOX_WORKID value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	case PARSE_STATE_MSGBOX_STYLE:
#		{
#			if( token == "," )
#			{
#				eState = PARSE_STATE_MSGBOX_POPUP;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "MSGBOX_STYLE Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					RwUInt32 flagMsgBoxStyle = (RwUInt32)( atoi( token.c_str() ) );

#					// 추후 NetMessageBox와 통합 예정.
#					//if( stAlarmItem.uType & ALARM_TYPE_MSGBOX )
#					//{
#					//	if( uMsgBoxStyle == MBT_CANCEL )
#					//	{
#					//		ErrorMessage( wstrStringID.c_str(), "CAlarmManager::ParseData : LOBBY_MSGBOX doesn't support Cancel type" );
#					//		return FALSE;
#					//	}
#					//}
#					//else if( stAlarmItem.uType & ALARM_TYPE_LOBBY_MSGBOX )
#					//{
#					//	if( uMsgBoxStyle == MBT_INPUT )
#					//	{
#					//		ErrorMessage( wstrStringID.c_str(), "CAlarmManager::ParseData : LOBBY_MSGBOX doesn't support INPUT type" );
#					//		return FALSE;
#					//	}
#					//}

#					stAlarmItem.flagMsgBoxStyle = flagMsgBoxStyle;
#					bReadData = FALSE;
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "MSGBOX_STYLE value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	case PARSE_STATE_MSGBOX_POPUP:
#		{
#			if( token == "," )
#			{
#				eState = PARSE_STATE_MSGBOX_TIME;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "MSGBOX_POPUP Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					stAlarmItem.bMsgBoxPopup = (RwUInt32)( atoi( token.c_str() ) );
#					bReadData = FALSE;
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "MSGBOX_POPUP value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	case PARSE_STATE_MSGBOX_TIME:
#		{
#			if( token == "," )
#			{
#				eState = PARSE_STATE_MSGBOX_DUPLICATE;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "MSGBOX_TIME Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					stAlarmItem.fMsgBoxShowTime = (RwReal)( atof( token.c_str() ) );
#					bReadData = FALSE;
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "MSGBOX_TIME value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	case PARSE_STATE_MSGBOX_DUPLICATE:
#		{
#			if( token == "," )
#			{
#				eState = PARSE_STATE_MSGBOX_CUSTOM_BTN_STRING;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "MSGBOX_Duplicate Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					stAlarmItem.bAcceptDuplicate = (RwUInt32)( atoi( token.c_str() ) );
#					bReadData = FALSE;
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "MSGBOX_Duplicate value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	case PARSE_STATE_MSGBOX_CUSTOM_BTN_STRING:
#		{
#			if( token == "," )
#			{
#				eState = PARSE_STATE_MSGBOX_CUSTOM_BTN_WORKID;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				stCustomBtn.uiWorkID = MBW_NONE;
#				stAlarmItem.listCustomBtn.push_back( stCustomBtn );
#				stCustomBtn.Init();

#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "MSGBOX_CUSTOM_BTN_STRING Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					DefIt = mapDefOption.find( token );
#					if( DefIt != mapDefOption.end() )
#					{
#						stCustomBtn.uiStringID = (*DefIt).second;
#						bReadData = FALSE;
#					}
#					else
#					{
#						ErrorMessage( strStringID.c_str(), "MSGBOX_CUSTOM_BTN_STRING StringID is Invalid" );
#						return FALSE;
#					}
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "MSGBOX_CUSTOM_BTN_STRING value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	case PARSE_STATE_MSGBOX_CUSTOM_BTN_WORKID:
#		{
#			if( token == "," )
#			{
#				stAlarmItem.listCustomBtn.push_back( stCustomBtn );
#				stCustomBtn.Init();

#				eState = PARSE_STATE_MSGBOX_CUSTOM_BTN_STRING;
#				bReadData = TRUE;
#			}
#			else if( token == ";" )
#			{
#				stAlarmItem.listCustomBtn.push_back( stCustomBtn );
#				stCustomBtn.Init();

#				eState = PARSE_STATE_ALARM_ID;
#				bReadData = TRUE;
#				bInsertData = TRUE;
#			}
#			else if( token == "=" )
#			{
#				ErrorMessage( strStringID.c_str(), "MSGBOX_CUSTOM_BTN_WORKID Invalid parameter" );
#				return FALSE;
#			}
#			else
#			{
#				if( bReadData )
#				{
#					WorkIt = m_mapWorkID.find( token );
#					if( WorkIt != m_mapWorkID.end() )
#					{
#						stCustomBtn.uiWorkID = (*WorkIt).second;
#						bReadData = FALSE;
#					}
#					else
#					{
#						ErrorMessage( strStringID.c_str(), "MSGBOX_CUSTOM_BTN_WORKID StringID is Invalid" );
#						return FALSE;
#					}
#				}
#				else
#				{
#					ErrorMessage( strStringID.c_str(), "MSGBOX_CUSTOM_BTN_WORKID value input is twiced" );
#					return FALSE;
#				}
#			}
#		}
#		break;
#	}

#	if( bInsertData )
#	{
#		DefIt = mapDefOption.find( strStringID );
#		if( DefIt != mapDefOption.end() )
#		{
#			if( bServer )
#				m_mapServerAlarm[(*DefIt).second] = stAlarmItem;
#			else
#				m_mapClientAlarm[(*DefIt).second] = stAlarmItem;
#		}
#		else
#		{
#			ErrorMessage( strStringID.c_str(), "Insert Phase Mismatched String ID" );
#			return FALSE;
#		}

#		bInsertData = FALSE;
#		stAlarmItem.Init();
#	}
#}

#	return TRUE;
#}

def ParseData(self, dispParser, strFilename, bServer) -> "RwBool":
    fnTokenPack = None

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_LANGUAGE:
        fnTokenPack = LanguagePackLoad

    CNtlTokenizer lexer( strFilename, fnTokenPack )

    if not lexer.IsSuccess():
        return False

    class EParseState(IntEnum):
        PARSE_STATE_ALARM_ID = auto()
        PARSE_STATE_ALARM_TYPE = auto()

        # PARSE_STATE_MSGBOX_WORKID,
        # PARSE_STATE_MSGBOX_STYLE,
        # PARSE_STATE_MSGBOX_POPUP,
        # PARSE_STATE_MSGBOX_TIME,
        # PARSE_STATE_MSGBOX_DUPLICATE,

        PARSE_STATE_POPUP = auto()
        PARSE_STATE_HAS_INPUT = auto()
        PARSE_STATE_UNKNOW3 = auto()
        PARSE_STATE_UNKNOW4 = auto()
        PARSE_STATE_UNKNOW5 = auto()


        PARSE_STATE_MSGBOX_BTN_HAS_BUTTON = auto()  # bool
        PARSE_STATE_MSGBOX_BTN_MSG_STRING = auto()  # string
        PARSE_STATE_MSGBOX_BTN_TOOLTIP_STRING = auto()  # string

    #
    # 1- PARSE_STATE_ALARM_ID (string)
    # 2- PARSE_STATE_ALARM_TYPE (byte)
    # 3,4,5,6,7- BYTE unknown
    #
    # 8, 9, 10 = seems like 1 struct (bool {USE BUTTON?}, string {BUTTON MESSAGE}, string {BUTTON TOOL-TIP MESSAGE}) default: false, NOT_DEFINE, NO_TOOLTIP
    # 11, 12, 13 = same group
    # 14, 15, 16 = same group
    # 17, 18, 19 = same group

    eState = PARSE_STATE_ALARM_ID
    mapDefOption = dispParser.GetDataOptions()
    DataIt: "CDisplayParser.MapDataOption.const_iterator" = None

    strStringID: "str" = None
    bReadData = True
    bInsertData = False
    byBtnCount = 0

    stAlarmItem: "sALARMITEM" = None
    stButtons: "sMsgBoxCustomBtn" = None

    while True:
        token = lexer.PeekNextToken()

        if token.empty():
            break

        match eState:
            case PARSE_STATE_ALARM_ID:
                if token == ",":
                    if strStringID.empty():
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_ALARM_ID is invalid" )
                        return False

                    eState = PARSE_STATE_ALARM_TYPE
                    bReadData = True
                else:
                    if bReadData:
                        strStringID = token
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_ALARM_ID value input is twiced")
                        return False
            break
            case PARSE_STATE_ALARM_TYPE:
                if token == ",":
                    eState = PARSE_STATE_POPUP
                    bReadData = True

                    if stAlarmItem.uType == 0:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_ALARM_TYPE is invalid")
                else:
                    if bReadData:
                        stAlarmItem.uType = RwUInt32( atoi(token.c_str() ) )
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_ALARM_TYPE value input is twiced")
                        return False
            break
            case PARSE_STATE_POPUP:
                if token == ",":
                    eState = PARSE_STATE_HAS_INPUT
                    bReadData = True
                else:
                    if bReadData:
                        stAlarmItem.bMsgBoxPopup = atoi(token.c_str())
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_UNKNOW value input is twiced")
                        return False
            break
            case PARSE_STATE_HAS_INPUT:
                if token == ",":
                    eState = PARSE_STATE_UNKNOW3
                    bReadData = True
                else:
                    if bReadData:
                        stAlarmItem.bHasInput = (atoi(token.c_str()))
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_UNKNOW2 value input is twiced")
                        return False
            break
            case PARSE_STATE_UNKNOW3:
                if token == ",":
                    eState = PARSE_STATE_UNKNOW4
                    bReadData = True
                else:
                    if bReadData:
                        stAlarmItem.nUnknown3 = (atoi(token.c_str()))
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_UNKNOW3 value input is twiced")
                        return False
            break
            case PARSE_STATE_UNKNOW4:
                if token == ",":
                    eState = PARSE_STATE_UNKNOW5
                    bReadData = True
                else:
                    if bReadData:
                        stAlarmItem.nUnknown4 = (atoi(token.c_str()))
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_UNKNOW4 value input is twiced")
                        return False
            break
            case PARSE_STATE_UNKNOW5:
                if token == ",":
                    eState = PARSE_STATE_MSGBOX_BTN_HAS_BUTTON
                    bReadData = True
                else:
                    if bReadData:
                        stAlarmItem.nUnknown5 = (atoi(token.c_str()))
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_UNKNOW5 value input is twiced")
                        return False
            break
            case PARSE_STATE_MSGBOX_BTN_HAS_BUTTON:
                if token == ",":
                    eState = PARSE_STATE_MSGBOX_BTN_MSG_STRING
                    bReadData = True
                else:
                    if bReadData:
                        stButtons.bHasButton = (atoi(token.c_str()))
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_MSGBOX_BTN_HAS_BUTTON value input is twiced")
                        return False
            break
            case PARSE_STATE_MSGBOX_BTN_MSG_STRING:
                if token == ",":
                    eState = PARSE_STATE_MSGBOX_BTN_TOOLTIP_STRING
                    bReadData = True
                else:
                    if bReadData:
                        stButtons.strMessage = token
                        bReadData = False
                    else:
                        ErrorMessage( strStringID.c_str(), "PARSE_STATE_MSGBOX_BTN_MSG_STRING value input is twiced" )
                        return False
            break

            case PARSE_STATE_MSGBOX_BTN_TOOLTIP_STRING:
                if token == ",":
                    eState = PARSE_STATE_MSGBOX_BTN_HAS_BUTTON
                    bReadData = True

                    if stButtons.bHasButton == True:
                        stAlarmItem.listCustomBtn.push_back(stButtons)

                    stButtons.Init()
                elif token == ";":
                    if stButtons.bHasButton == True:
                        stAlarmItem.listCustomBtn.push_back(stButtons)

                    stButtons.Init()

                    eState = PARSE_STATE_ALARM_ID
                    bReadData = True
                    bInsertData = True
                else:
                    if bReadData:
                        stButtons.strToolTip = token
                        bReadData = False
                    else:
                        ErrorMessage(strStringID.c_str(), "PARSE_STATE_MSGBOX_BTN_TOOLTIP_STRING value input is twiced")
                        return False
            break

        if bInsertData:
            DataIt = mapDefOption.find(strStringID)
            if DataIt != mapDefOption.end():
                #if(strStringID == "AUTH_USER_NOT_FOUND")
                #	DBO_WARNING_MESSAGE(strStringID.c_str() << " - HAS BUTTONS: " << (int)stAlarmItem.listCustomBtn.size());

                if bServer:
                    m_mapServerAlarm[(*DataIt).first] = stAlarmItem
                else:
                    m_mapClientAlarm[(*DataIt).first] = stAlarmItem
            else:
                pass  # TODO(snake): port the rest of this
                #	ErrorMessage(strStringID.c_str(), "Insert Phase Mismatched String ID" );
                #return FALSE;

            bInsertData = False
            stAlarmItem.Init()

    return True

def ErrorMessage(self, szID, szErrText) -> "VOID":
    NTL_ASSERTFAIL( "[ " << szID << " ] " << szErrText )

def ErrorMessage(self, wszID, szErrText) -> "VOID":
    acBuffer = [None] * 1024  # was RwChar[1024]
    .WideCharToMultiByte( GetACP(), 0, wszID, -1, acBuffer, 1024, None, None )
    NTL_ASSERTFAIL( "[" << acBuffer << " ] " << szErrText )

def CloneClientAlarm(self, strNewKey, strTemplateKey) -> "VOID":
    if m_mapClientAlarm.find(strNewKey) != m_mapClientAlarm.end():
        return

    dict.iterator it = m_mapClientAlarm.find(strTemplateKey)
    if it == m_mapClientAlarm.end():
        return

    m_mapClientAlarm[strNewKey] = it.second
