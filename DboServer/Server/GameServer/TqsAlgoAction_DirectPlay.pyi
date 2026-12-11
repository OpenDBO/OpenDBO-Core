# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_DirectPlay.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_DirectPlay.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_DIRECTPLAY_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_DIRECTPLAY_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)

from NtlDirection.h_.._enum_eDIRECTION_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)


class CTqsAlgoAction_DirectPlay(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eDirectionType: "eDIRECTION_TYPE" = None

    self.m_directTblidx: "TBLIDX" = None

    self.m_bSynchronize: "bool" = None

    self.m_bCanSkip: "bool" = None

    self.m_dwWaitTime: "DWORD" = None

    self.m_bEnding: "bool" = None


# #endif
