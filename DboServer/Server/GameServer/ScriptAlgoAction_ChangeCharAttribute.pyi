# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_ChangeCharAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_ChangeCharAttribute.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_CHANGECHARATTRIBUTE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_CHANGECHARATTRIBUTE_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_ChangeCharAttribute(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eTargetType: "eOBJTYPE" = None

    self.m_dwTargetIndex: "DWORD" = None

    self.m_bUseNickname: "bool" = None

    self.m_nicknameTblidx: "TBLIDX" = None

    self.m_bySizeRate: "BYTE" = None

    self.m_byImmortalMode: "BYTE" = None

    self.m_byLpBlockRate: "BYTE" = None



# #endif
