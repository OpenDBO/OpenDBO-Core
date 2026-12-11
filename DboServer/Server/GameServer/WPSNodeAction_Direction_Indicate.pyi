# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_Direction_Indicate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_Direction_Indicate.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_DIRECTIONINDICATE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_DIRECTIONINDICATE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

from NtlDirection.h_.._enum_eDIRECTION_INDICATE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)
CNtlVector = object  # forward declaration (python: "what is a forward declaration")

class CWPSNodeAction_Direction_Indicate(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True


    # public:  (we are all consenting adults here)

    self.m_bIndicate: "bool" = None

    self.m_eIndicateType: "eDIRECTION_INDICATE_TYPE" = None

    self.m_bAutoHide: "bool" = None

    self.m_tblidx: "TBLIDX" = None

    self.m_vLoc: "CNtlVector" = None



# #endif
