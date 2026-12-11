# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLMessageSys.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLMessageSys.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLMessageSys.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


from DLEventDef import *  # noqa: F403 (it is fine)


CDLMsgFinder = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
# CDLMessageSys
#
#////////////////////////////////////////////////////////////////////////


class CDLMessageSys:
    # protected:  (we are all consenting adults here)
    self.m_pMsgFinder: "CDLMsgFinder" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def DLMessageProc(self, eMsg, pData) -> None: ...
