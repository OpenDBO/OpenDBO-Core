# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_Say.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_Say.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_SAY__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_SAY__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from NtlChat import *  # noqa: F403 (it is fine)


class CSPSNodeAction_Say(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_byDialogType: "eCHAR_DIALOG_TYPE" = None

    self.m_textTblidx: "TBLIDX" = None

    self.m_strText: "CNtlString" = None


# #endif
