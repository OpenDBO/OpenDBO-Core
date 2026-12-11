# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlHttpDownLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlHttpDownLoader.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlHttpDownLoader.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 2. 5.
# Abstract		:
#
# Desc         : Patch Server의 File을 Http Protocol으로 다운 받는다.
#
# pragma once: Python only imports a module once, so this is now a feature
from NtlDownLoader import *  # noqa: F403 (it is fine)
from NtlEventDownLoader import *  # noqa: F403 (it is fine)

class CNtlHttpDownLoader(CNtlDownLoader):
    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, rhs):
        pass

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def RequestFile(self, pszServerName, pszServerPath, pszServerFileName, pszClientPath, pszClientFileName) -> "BOOL": ...

    def DestroyInstance(self) -> None:
        CNtlDownLoader.DestroyInstance()

    def GetInstance(self) -> "CNtlDownLoader":
        if s_pInstance == None:
            s_pInstance = CNtlHttpDownLoader
        ASSERT(s_pInstance != None)
        return s_pInstance
