# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoBase.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_BASE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_BASE_H__ = True

from ScriptAlgoDefine import *  # noqa: F403 (it is fine)
from ControlStateComposite import *  # noqa: F403 (it is fine)

from WpsAlgoObject import *  # noqa: F403 (it is fine)


class CScriptAlgoBase(CControlStateComposite):

    # public:  (we are all consenting adults here)


    def __init__(self, pOwner, controlID, lpszControlName):
        m_pOwner(pOwner),
    def CControlStateComposite(self, controlID, lpszControlName):
        pass  # TODO(snake): port the rest of this

    def __del__(self):
        pass


    # public:  (we are all consenting adults here)

    def GetOwner(self) -> "CWpsAlgoObject":
        return m_pOwner

    # private:  (we are all consenting adults here)

    self.m_pOwner: "CWpsAlgoObject" = None


# #endif
