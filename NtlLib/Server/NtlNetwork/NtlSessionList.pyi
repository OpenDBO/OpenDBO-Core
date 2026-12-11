# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSessionList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSessionList.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	SessionList.h
#
#	Begin		:	2007-01-02
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSessionListBase import *  # noqa: F403 (it is fine)

class CNtlSessionList(CNtlSessionListBase):

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Add(self, pSession) -> "bool": ...

    def Remove(self, pSession) -> "bool": ...

    def ValidCheck(self, dwTickTime) -> None: ...
