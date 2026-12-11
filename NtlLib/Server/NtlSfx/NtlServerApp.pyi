# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSfx/NtlServerApp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSfx/NtlServerApp.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlServerApp.h
#
#	Begin		:	2007-01-17
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlThread import *  # noqa: F403 (it is fine)

import tchar  # surely this is on PyPI

from NtlNetwork import *  # noqa: F403 (it is fine)

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlPerformance import *  # noqa: F403 (it is fine)


CNtlSessionFactory = object  # forward declaration (python: "what is a forward declaration")
CNtlServerLog = object  # forward declaration (python: "what is a forward declaration")

class CNtlServerApp(CNtlRunObject, CNtlSingleton<CNtlServerApp>):
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)


    # virtual

    def OnInitApp(self) -> "int": ...

    def OnCreate(self) -> "int": ...

    def OnCommandArgument(self, argc, argv) -> "int": ...

    def OnConfiguration(self, lpszConfigFile) -> "int": ...

    def OnAppStart(self) -> "int": ...

    def OnRun(self) -> None: ...

    def OnCommandInput(self, sCmd) -> "BOOL": ...


    # public:  (we are all consenting adults here)


    def Create(self, argc, argv, lpszConfigFile=None) -> "int": ...

    def Destroy(self) -> None: ...

    def Start(self, bAutoDelete=False) -> None: ...

    def Stop(self) -> None: ...

    def WaitForTerminate(self) -> None: ...

    def Send(self, hSession, pPacket) -> "int":
        return m_network.Send(hSession, pPacket)

    def SendTo(self, pSession, pPacket) -> "int":
        return m_network.Send(pSession, pPacket)


    def GetNetwork(self) -> "CNtlNetwork":
        return &m_network

    #	CNtlPerformance *				GetPerformance() { return &m_performance; }

    def GetServerLog(self) -> "CNtlServerLog":
        return m_pServerLog

    def SetConfigFileName(self, lpszAppName, lpszFileName) -> None: ...

    def WaitCommandInput(self) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # private:  (we are all consenting adults here)

    def run(self) -> None:
        self.OnRun()


    # protected:  (we are all consenting adults here)

    self.m_pSessionFactory: "CNtlSessionFactory" = None

    self.m_pServerLog: "CNtlServerLog" = None

    self.m_network: "CNtlNetwork" = None

    #	CNtlPerformance					m_performance;

    self.m_nMaxSessionCount: "int" = None

    self.m_strConfigFile: "str" = None

    self.m_strEncryptionKeyFileDirectory: "str" = None


    # private:  (we are all consenting adults here)

    self.m_pAppThread: "CNtlThread" = None

NtlSfxGetApp = lambda : CNtlServerApp.GetInstance()
g_pApp = NtlSfxGetApp()
