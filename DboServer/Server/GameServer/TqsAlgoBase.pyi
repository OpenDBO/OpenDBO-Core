# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoBase.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_SCRIPT_ALGO_DBOG_BASE_H__  (preprocessor? i barely know her)
__TQS_SCRIPT_ALGO_DBOG_BASE_H__ = True

from ScriptAlgoDefine import *  # noqa: F403 (it is fine)
from ControlStateComposite import *  # noqa: F403 (it is fine)

from TqsAlgoObject import *  # noqa: F403 (it is fine)


class CTqsAlgoBase(CControlStateComposite):

    # public:  (we are all consenting adults here)

    def __init__(self, pOwner, controlID, lpszControlName):
        m_pOwner(pOwner),
    def CControlStateComposite(self, controlID, lpszControlName):
        pass  # TODO(snake): port the rest of this

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def GetOwner(self) -> "CTqsAlgoObject":
        return m_pOwner

    # private:  (we are all consenting adults here)

    self.m_pOwner: "CTqsAlgoObject" = None


# #endif
