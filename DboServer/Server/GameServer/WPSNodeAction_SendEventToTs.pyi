# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_SendEventToTs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_SendEventToTs.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_SENDEVENTTOTS__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_SENDEVENTTOTS__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

CNtlVector = object  # forward declaration (python: "what is a forward declaration")

class CWPSNodeAction_SendEventToTs(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    self.m_byTriggerType: "BYTE" = None

    self.m_eApplyType: "eSSD_TSEVENT_APPLY_TYPE" = None

    self.m_byTargetType: "BYTE" = None

    self.m_targetTblidx: "TBLIDX" = None

    self.m_vLoc: "CNtlVector" = None

    self.m_fRadius: "float" = None

    self.m_teId: "DWORD" = None



# #endif
