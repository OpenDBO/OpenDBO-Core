# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_PlayJingle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_PlayJingle.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_PLAY_JINGLE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_PLAY_JINGLE_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsAlgoAction_PlayJingle(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bApplyFadeInOut: "bool" = None

    self.m_strName: "CNtlString" = None


# #endif
