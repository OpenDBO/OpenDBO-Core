# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrVariableContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SvrScrVariableContainer.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SRV_SCR_VARIABLE_CONTAINER__  (preprocessor? i barely know her)
__SERVER_SRV_SCR_VARIABLE_CONTAINER__ = True

from ControlScriptGlobal import *  # noqa: F403 (it is fine)

CControlState = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")
CSvrScrVariableMap = object  # forward declaration (python: "what is a forward declaration")

class CSvrScrVariableContainer:

    class eCONTAINER_TYPE(IntEnum):
        CONTAINER_VARIABLEMAP = auto()
        CONTAINER_SCRIPTNODE = auto()
        CONTAINER_CONTROLSTATE = auto()

    # public:  (we are all consenting adults here)

    def __init__(self, pControlSate): ...
    def __init__(self, pScriptNode): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetVariable(self, name) -> "sSSD_VARIABLE": ...

    def UpdateVariable(self, name, sVariable) -> "eSSD_VARIABLE_RESULT": ...


    # private:  (we are all consenting adults here)

    self.m_eContainerType: "eCONTAINER_TYPE" = None

    self.m_pVarialbeMap: "CSvrScrVariableMap" = None

    self.m_pScriptNode: "CControlScriptNode" = None

    self.m_pControlState: "CControlState" = None


# #endif
