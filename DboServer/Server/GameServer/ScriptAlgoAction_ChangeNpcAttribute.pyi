# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_ChangeNpcAttribute.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_ChangeNpcAttribute.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_CHANGENPCATTRIBUTE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_CHANGENPCATTRIBUTE_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

from NtlObject.h_.._enum_eRELATION_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_ChangeNpcAttribute(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_targetTblidx: "TBLIDX" = None

    self.m_bApplyRelationPc: "bool" = None

    self.m_eRelationPc: "eRELATION_TYPE" = None



# #endif
