# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_SendAISEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_SendAISEvent.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_SENDAISEVENT__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_SENDAISEVENT__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWPSNodeAction_SendAISEvent(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_eObjType: "eOBJTYPE" = None

    self.m_targetTblidx: "TBLIDX" = None

    self.m_eventID: "DWORD" = None



# #endif
