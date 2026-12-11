# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_Switch.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_Switch.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_SWITCH__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_SWITCH__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWPSNodeAction_Switch(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True

    # private:  (we are all consenting adults here)

    #virtual bool				AttachScript(CControlState* pControlState, CControlStateFactory* pControlFactory, bool bAttachCurrent);

    #void						AttachCase();

    # public:  (we are all consenting adults here)

    self.m_strCompareVariable: "str" = None



# #endif
