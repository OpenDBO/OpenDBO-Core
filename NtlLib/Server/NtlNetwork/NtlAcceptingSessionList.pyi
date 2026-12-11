# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlAcceptingSessionList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlAcceptingSessionList.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlAcceptingSessionList.h
#
#	Begin		:	25 OCT 17
#
#	Copyright	:	DBO GLOBAL
#
#	Author		:	DANEOS
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSessionListBase import *  # noqa: F403 (it is fine)

class CNtlAcceptingSessionList(CNtlSessionListBase):

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Add(self, pSession) -> "bool": ...

    def Remove(self, pSession) -> "bool": ...

    def ValidCheck(self, dwTickTime) -> None: ...
