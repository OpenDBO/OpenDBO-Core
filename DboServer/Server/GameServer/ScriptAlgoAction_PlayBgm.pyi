# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_PlayBgm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_PlayBgm.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_PLAY_BGM_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_PLAY_BGM_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsAlgoAction_PlayBgm(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bPlay: "bool" = None

    self.m_strName: "CNtlString" = None

    self.m_bLoop: "bool" = None

    self.m_bPrevBgmFadeOut: "bool" = None

    self.m_dwDelay: "DWORD" = None


# #endif
