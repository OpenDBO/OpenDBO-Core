# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_Base.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_Base.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_H__ = True

from TqsAlgoBase import *  # noqa: F403 (it is fine)

class CTqsAlgoAction_Base(CTqsAlgoBase):

    # public:  (we are all consenting adults here)
    def __init__(self, pOwner, controlID, lpszControlName):
        def CTqsAlgoBase(self, pOwner, controlID, lpszControlName):
            pass  # TODO(snake): port the rest of this

    def __del__(self):
        pass


# #endif
