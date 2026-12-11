# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlNetworkProcessor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlNetworkProcessor.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlNetworkProcessor.h
#
#	Begin		:	2007-01-16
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


#---------------------------------------------------------------------------------------
# Sequential treatment for Accept / Connect / Receive / Close Event taking place on the network
#---------------------------------------------------------------------------------------
CNtlNetwork = object  # forward declaration (python: "what is a forward declaration")
CNtlSession = object  # forward declaration (python: "what is a forward declaration")

class CNtlNetworkProcessor(CNtlRunObject):
    # public:  (we are all consenting adults here)

    def __init__(self, pNetwork): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "int": ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def PostNetEvent(self, wParam, lParam) -> "int": ...

    def Run(self) -> None: ...

    def Close(self) -> None: ...

    def SendNetEvent(self, wParam, lParam) -> "int": ...

    def ProcessNetEvent(self, netEvent, pSession) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_hEventIOCP: "HANDLE" = None
#-----------------------------------------------------------------------------------
