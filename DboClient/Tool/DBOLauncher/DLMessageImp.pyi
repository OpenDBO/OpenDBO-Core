# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLMessageImp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLMessageImp.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLMessageImp.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


from DLMessageDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLMsgFinder
#
#////////////////////////////////////////////////////////////////////////


class CDLMsgFinder:
    # public:  (we are all consenting adults here)
    mapdef_MsgList = dict

    # protected:  (we are all consenting adults here)
    self.m_strDefMsg: "CString" = None
    self.m_defMsgList: "mapdef_MsgList" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def FindString(self, eMsg) -> "CString": ...

    # protected:  (we are all consenting adults here)
    def RegString(self) -> None:
        return


#////////////////////////////////////////////////////////////////////////
#
# CDLMsgFinder_KOR
#
#////////////////////////////////////////////////////////////////////////


class CDLMsgFinder_KOR(CDLMsgFinder):
    # protected:  (we are all consenting adults here)
    def RegString(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLMsgFinder_JPN
#
#////////////////////////////////////////////////////////////////////////


class CDLMsgFinder_JPN(CDLMsgFinder):
    # protected:  (we are all consenting adults here)
    def RegString(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLMsgFinder_ENG
#
#////////////////////////////////////////////////////////////////////////


class CDLMsgFinder_ENG(CDLMsgFinder):
    # protected:  (we are all consenting adults here)
    def RegString(self) -> None: ...
