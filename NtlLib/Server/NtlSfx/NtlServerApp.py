# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSfx/NtlServerApp.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSfx/NtlServerApp.cpp` (330 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ServerApp.cpp
#
#	Begin		:	2007-01-04
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlServerApp import *  # noqa: F403 (it is fine)

from NtlSessionFactory import *  # noqa: F403 (it is fine)
from NtlServerLog import *  # noqa: F403 (it is fine)

from NtlString import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)
from NtlMiniDump import *  # noqa: F403 (it is fine)

import iostream  # surely this is on PyPI
import stdlib  # surely this is on PyPI


# #if defined(_WIN32)  (preprocessor? i barely know her)
class Anonymous:  # namespace (namespaces are just classes if you squint)
    # a CRT function got a bad argument, such as wcscpy_s with an unterminated string from a client.
    # Returning from here makes that call fail with an error code instead of ending the whole server.
    def OnInvalidParameter(expression, function, file, line, reserved) -> "void __cdecl":
        ERR_LOG(LOG_SYSTEM, "CRT invalid parameter: the call was refused and returned an error")
# #endif


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
s_miniDump: "CNtlMiniDump" = None  # 프로그램 예외발생시의 메모리 덤프 오브젝트
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pSessionFactory = None
    m_pServerLog = None
    m_nMaxSessionCount = 0
    m_pAppThread = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_network.Destroy()
    Terminate()

    SAFE_DELETE( m_pSessionFactory )
    SAFE_DELETE( m_pServerLog )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, argc, argv, lpszConfigFile=None */) -> "int":
    rc = 0

    # #if defined(_WIN32)
    _set_invalid_parameter_handler(OnInvalidParameter)
    # #endif

    SetConfigFileName(argv[0], lpszConfigFile)

    rc = OnConfiguration( m_strConfigFile.c_str() )
    if NTL_SUCCESS != rc:
        return rc

    rc = OnCommandArgument( argc, argv )
    if NTL_SUCCESS != rc:
        return rc

    rc = OnInitApp()
    if NTL_SUCCESS != rc:
        return rc

    rc = CNtlServerApp.OnCreate()
    if NTL_SUCCESS != rc:
        return rc
    rc = OnCreate()
    if NTL_SUCCESS != rc:
        return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnInitApp(self) -> "int":
    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCreate(self) -> "int":
    # int rc = m_performance.Create();
    # if( NTL_SUCCESS != rc )
    # {
    # return rc;
    # }

    rc = m_network.Create(m_pSessionFactory, m_strEncryptionKeyFileDirectory.c_str(), m_nMaxSessionCount)
    if NTL_SUCCESS != rc:
        return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCommandArgument(self, argc, argv) -> "int":
    UNREFERENCED_PARAMETER( argc )
    UNREFERENCED_PARAMETER( argv )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnConfiguration(self, lpszConfigFile) -> "int":
    UNREFERENCED_PARAMETER( lpszConfigFile )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnAppStart(self) -> "int":
    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnRun(self) -> None:
    while IsRunnable():
        NTL_PRINT(PRINT_SYSTEM, "Run")


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCommandInput(self, sCmd) -> "BOOL":
    if sCmd == "exit" or sCmd == "quit":
        return False
    elif sCmd == "help":
        std.cout << "help - display text command \n" << std.endl
        std.cout << "quit, exit - quit this deamon \n" << std.endl

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Start(self, bAutoDelete=False */) -> None:
    if None == m_pSessionFactory:
        NTL_LOG_ASSERT("NULL == m_pSessionFactory")

    m_pAppThread = tThreadFactory.Instance().CreateThread( self, "NtlSfxAppThread", bAutoDelete )
    m_pAppThread.Start()

    OnAppStart()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Stop(self) -> None:
    tThreadFactory.Instance().CloseAll()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def WaitForTerminate(self) -> None:
    GetThread().Join()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetConfigFileName(self, lpszAppName, lpszFileName) -> None:
    if lpszFileName:
        m_strConfigFile = lpszFileName
    else:
        pos: "str.size_type" = None

        m_strConfigFile = lpszAppName

        pos = m_strConfigFile.rfind(".")
        # Linux executables have no extension: strip only a dot inside the file name
        sep = m_strConfigFile.find_last_of("\\/")
        if pos != str.npos and ( sep == str.npos or pos > sep ):
            m_strConfigFile.erase(pos)

        m_strConfigFile += ".ini"


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def WaitCommandInput(self) -> None:
    str: "str" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not IsRunnable():
            break

        std.cout << "Cmd > "
        std.cin >> str


    if not (OnCommandInput(str)): break  # end of do-while

    Stop()
