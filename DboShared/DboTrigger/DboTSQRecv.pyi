# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSQRecv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSQRecv.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSQRECV_H_  (preprocessor? i barely know her)
_DBO_TSQRECV_H_ = True


from DboTSTRecv import *  # noqa: F403 (it is fine)


#
# Quest receiver


@dataclass  # was a struct
class sQRUN_PARAM(sTRUN_PARAM):
    # public:  (we are all consenting adults here)
    def __init__(self):
        return

    # public:  (we are all consenting adults here)
    def Init(self) -> None:
        sTRUN_PARAM.Init()


class CDboTSQRecv(CDboTSTRecv):
    NTL_TS_DECLARE_RTTI

    # Methods
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, pEntity, pParam) -> "NTL_TSRESULT": ...


# #endif
