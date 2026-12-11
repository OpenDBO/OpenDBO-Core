# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/AlarmManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/AlarmManager.h` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: AlarmManager.h
# Desc:
#
# 2006.05.18 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __ALARM_MANAGER_H__  (preprocessor? i barely know her)
__ALARM_MANAGER_H__ = True

from DboDef import *  # noqa: F403 (it is fine)
from DisplayParser import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sALARMITEM:
    def __init__(self):
        Init()

    def __init__(self, flagAlarmType, fShowTime=0.0, bPopup=False, hasinput=False, n3=0, n4=0, n5=0):
        uType = flagAlarmType
        fMsgBoxShowTime = fShowTime
        bMsgBoxPopup = bPopup
        bHasInput = hasinput
        nUnknown3 = n3
        nUnknown4 = n4
        nUnknown5 = n5

    def Init(self, arg1) -> "VOID":
        uType = 0x04  # ALARM_TYPE_CHAT_WARN;
        # uWorkID = MBW_NONE;
        # flagMsgBoxStyle = MBTF_OK;
        # bMsgBoxPopup = TRUE;
        # bAcceptDuplicate = TRUE;
        fMsgBoxShowTime = 0.0
        bMsgBoxPopup = False
        bHasInput = False
        nUnknown3 = 0
        nUnknown4 = 0
        nUnknown5 = 0
        listCustomBtn.clear()

    self.uType: "RwUInt32" = None
    #
    # RwUInt32	flagMsgBoxStyle;
    # RwBool		bMsgBoxPopup;
    # RwBool		bAcceptDuplicate;
    self.fMsgBoxShowTime: "RwReal" = None
    self.bMsgBoxPopup: "RwBool" = None
    self.bHasInput: "RwBool" = None
    self.nUnknown3: "int" = None
    self.nUnknown4: "int" = None
    self.nUnknown5: "int" = None
    self.listCustomBtn: "list" = None

class CAlarmManager:
    # public:  (we are all consenting adults here)
    #! Enumuration
    enum eALARMTYPE { ALARM_TYPE_MSGBOX = 0x01,
    ALARM_TYPE_LOBBY_MSGBOX = 0x02,
    ALARM_TYPE_CHAT_WARN = 0x04,
    ALARM_TIMEFIXED_NOTIFY = 0x08,
    ALARM_ACTION_NOTIFY = 0x10,
    ALARM_TYPE_CHAT_NOTICE = 0x20,
    ALARM_TYPE_LOG = 0x40,
    ALARM_TYPE_CONSOLE = 0x80,

@dataclass  # was a struct
class _stREPEATMESSAGECHECK:
    self.nLastChatMessageType: "RwInt32" = None
    self.strLastChatMessageID: "str" = None
    self.nRepeatCount: "RwInt32" = None

#! Operation
def AlarmMessage(string, bServerSync=False, pExData=None, fShowTime=0.0, nUknown=0, nUknown2=0) -> "VOID": ...
def AlarmMessage(szText, uType=ALARM_TYPE_CHAT_WARN, strKey=None, bPopup=True, bHasInput=False, fShowTime=0.0, pExData=None, plistCustomBtn=None) -> "VOID": ...
def FormattedAlarmMessage(string, bServerSync, pExData, *args) -> "VOID": ...
def vFormattedAlarmMessage(string, bServerSync, pExData, ArgList) -> "VOID": ...
def FormattedAlarmMessage(string, bServerSync, fShowTime, pExData, *args) -> "VOID": ...
def vFormattedAlarmMessage(string, bServerSync, fShowTime, pExData, ArgList) -> "VOID": ...
def FormattedAlarmMessage(szText, *args) -> "VOID": ...

#/ registers strNewKey with the alarm type and buttons of strTemplateKey, for strings the message table has no entry for
def CloneClientAlarm(strNewKey, strTemplateKey) -> "VOID": ...
def vFormattedAlarmMessage(szText, ArgList) -> "VOID": ...

#/ MsgBox인 경우 Msg 및 Data의 교체만 이루어짐. 시간속성 사용 불가.
def UpdateAlarmMessage(string, bServerSync=False */, pExData=None */) -> "VOID": ...
def UpdateAlarmMessage(text, strKey, bServerSync=False */, pExData=None */) -> "VOID": ...
def UpdateFormattedAlarmMessage(string, bServerSync, pExData, *args) -> "VOID": ...
def UpdatevFormattedAlarmMessage(string, bServerSync, pExData, ArgList) -> "VOID": ...
#/

def ResetRepeatCheck(arg0) -> "VOID": ...

def ParseData(dispParser, strFilename, bServer) -> "RwBool": ...

#! Access
def GetInstance(arg0) -> "CAlarmManager": ...

# private:  (we are all consenting adults here)
#! Implementation
def AlarmProcess(pAlarmMsg, strKey, bServerSync, pExData, fShowTime, bMsgBoxUpdate=False) -> "VOID": ...
def SetServerHardCode(arg0) -> "VOID": ...
def SetClientHardCode(arg0) -> "VOID": ...
def RepeatCheck(eAlarmType, string, bServerSync) -> "RwBool": ...
def ErrorMessage(szID, szErrText) -> "VOID": ...
def ErrorMessage(wszID, szErrText) -> "VOID": ...

#! Variable
m_mapServerAlarm: "dict" = None
m_mapClientAlarm: "dict" = None
m_RepeatMessageCheck: "stREPEATMESSAGECHECK" = None

#! Prevented Constructor
def CAlarmManager(arg0): ...

def GetAlarmManager(arg0) -> "CAlarmManager":
    return CAlarmManager.GetInstance()

# #endif//__ALARM_MANAGER_H__
