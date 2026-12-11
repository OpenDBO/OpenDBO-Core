# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlLog.h` (212 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlLog.h
#
#	Begin		:	2006-01-05
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)

from NtlMiniDump import *  # noqa: F403 (it is fine)
from NtlBase import *  # noqa: F403 (it is fine)
from NtlString import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI
import crtdbg  # surely this is on PyPI
from NtlFile import *  # noqa: F403 (it is fine)


class eNTL_LOG_SOURCE(IntEnum):
    NTL_LOG_SOURCE_LOCAL = 0

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class eNTL_LOG_CHANNEL(IntEnum):
    LOG_FIRST = 0

    LOG_GENERAL = LOG_FIRST
    LOG_SYSTEM = auto()
    LOG_WARNING = auto()
    LOG_ASSERT = auto()
    LOG_NETWORK = auto()
    LOG_TRAFFIC = auto()
    LOG_USER = auto()
    LOG_QUEST = auto()
    LOG_SCRIPT = auto()
    LOG_BOTAI = auto()
    LOG_HACK = auto()
    LOG_RANKBATTLE = auto()

    LOG_LAST = auto()

@dataclass  # was a struct
class sLOG_BRIEF:
    self.nLine: "int" = None
    self.szFuntion: "CNtlString" = None
    self.szFile: "CNtlString" = None

LOGLIST = list
LOGLISTIT = LOGLIST.iterator

#-----------------------------------------------------------------------------------

def GetLogChannelString(byLogChannel) -> "LPCTSTR": ...

s_log_stream: "FILE" = None
#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CNtlLog(CNtlSingleton<CNtlLog>):
    # public:  (we are all consenting adults here)

    def __init__(self):
        .InitializeCriticalSection(m_loglock)
        m_dwDefaultLogSource = NTL_LOG_SOURCE_LOCAL
        ResetList()


    def __del__(self):
        ResetList()
        .DeleteCriticalSection(m_loglock)

    # public:  (we are all consenting adults here)

    def RegisterSource(self, dwSource, lpszSourceName) -> "int": ...

    def RegisterChannel(self, dwSource, byChannel, lpszChannelName, lpszFileNamePrefix, lpszFileNameSuffix) -> "int": ...

    def Log(self, byLogChannel, bDate, lpszFile, nLine, lpszFunc, lpszText, *args) -> None: ...

    def Log(self, lpszText, *args) -> None: ...


    # public:  (we are all consenting adults here)

    def GetDefaultLogSource(self) -> "DWORD":
        return m_dwDefaultLogSource

    def SetDefaultLogSource(self, dwDefaultLogSource) -> None: ...

    def AttachLogStream(self, fp) -> "int": ...

    def DetachLogStream(self) -> None: ...

    def RegisterBaseChannel(self, dwSource, lpszSourceName) -> "int": ...

    def ResetList(self) -> None: ...

    def IsNew(self, lpszFile, nLine, lpszFunc) -> "bool": ...

    # public:  (we are all consenting adults here)

    def UnitTest(self) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_loglock: "CRITICAL_SECTION" = None

    self.m_dwDefaultLogSource: "DWORD" = None
    self.m_listLog: "LOGLIST" = None



#-----------------------------------------------------------------------------------
# D → Date, L → Location
#-----------------------------------------------------------------------------------
g_pLog = CNtlLog.GetInstance()
# #if defined(_MSC_VER)  (preprocessor? i barely know her)
NTL_LOG = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, None, 0, None, LOGMSG, __VA_ARGS__ );
NTL_LOGD = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, None, 0, None, LOGMSG, __VA_ARGS__ )
NTL_LOGL = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, False, __FILE__, __LINE__, __FUNCTION__, LOGMSG, __VA_ARGS__ )
NTL_LOGDL = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, __VA_ARGS__ )
ERR_LOG = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, __VA_ARGS__ )
HACK_LOG = lambda LOGMSG, ... : ifg_pLog.Log( LOGMSG, __VA_ARGS__ )

# #if defined( _DEBUG ) && defined( _DEVEL )
NTL_LOG_ASSERT = lambda  LOGMSG, ... : None
{ \
if g_pLog:
    \
g_pLog.Log( LOG_ASSERT, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, __VA_ARGS__ ); \
if 1 == _CrtDbgReport( _CRT_ASSERT, __FILE__, __LINE__, __FUNCTION__, LOGMSG, __VA_ARGS__ ):
    \
_CrtDbgBreak(); \
# #elif defined( _DEBUG )
NTL_LOG_ASSERT = lambda  LOGMSG, ... : None
{ \
if g_pLog:
    \
g_pLog.Log( LOG_ASSERT, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, __VA_ARGS__ ); \
if g_pLog.IsNew( __FILE__, __LINE__, __FUNCTION__ ):
    \
{ \
CNtlMiniDump.Snapshot(); \
\
# #else
NTL_LOG_ASSERT = lambda  LOGMSG, ... : None
{ \
if g_pLog:
    \
g_pLog.Log( LOG_ASSERT, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, __VA_ARGS__ ); \
if g_pLog.IsNew( __FILE__, __LINE__, __FUNCTION__ ):
    \
{ \
CNtlMiniDump.Snapshot(); \
\
# #endif
# #else
# gcc/clang: ", ##__VA_ARGS__" drops the comma when no argument follows LOGMSG (MSVC does it implicitly).
NTL_LOG = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, None, 0, None, LOGMSG, ##__VA_ARGS__ );
NTL_LOGD = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, None, 0, None, LOGMSG, ##__VA_ARGS__ )
NTL_LOGL = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, False, __FILE__, __LINE__, __FUNCTION__, LOGMSG, ##__VA_ARGS__ )
NTL_LOGDL = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, ##__VA_ARGS__ )
ERR_LOG = lambda  LOGCHANNEL, LOGMSG, ... : ifg_pLog.Log( LOGCHANNEL, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, ##__VA_ARGS__ )
HACK_LOG = lambda LOGMSG, ... : ifg_pLog.Log( LOGMSG, ##__VA_ARGS__ )

# #if defined( _DEBUG ) && defined( _DEVEL )
NTL_LOG_ASSERT = lambda  LOGMSG, ... : None
{ \
if g_pLog:
    \
g_pLog.Log( LOG_ASSERT, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, ##__VA_ARGS__ ); \
if 1 == _CrtDbgReport( _CRT_ASSERT, __FILE__, __LINE__, __FUNCTION__, LOGMSG, ##__VA_ARGS__ ):
    \
_CrtDbgBreak(); \
# #elif defined( _DEBUG )
NTL_LOG_ASSERT = lambda  LOGMSG, ... : None
{ \
if g_pLog:
    \
g_pLog.Log( LOG_ASSERT, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, ##__VA_ARGS__ ); \
if g_pLog.IsNew( __FILE__, __LINE__, __FUNCTION__ ):
    \
{ \
CNtlMiniDump.Snapshot(); \
\
# #else
NTL_LOG_ASSERT = lambda  LOGMSG, ... : None
{ \
if g_pLog:
    \
g_pLog.Log( LOG_ASSERT, True, __FILE__, __LINE__, __FUNCTION__, LOGMSG, ##__VA_ARGS__ ); \
if g_pLog.IsNew( __FILE__, __LINE__, __FUNCTION__ ):
    \
{ \
CNtlMiniDump.Snapshot(); \
\
# #endif
# #endif // _MSC_VER
#-----------------------------------------------------------------------------------
