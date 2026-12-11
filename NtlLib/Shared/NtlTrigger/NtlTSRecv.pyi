# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSRecv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSRecv.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSRECEIVER_H_  (preprocessor? i barely know her)
_NTL_TSRECEIVER_H_ = True


from NtlTSUIObject import *  # noqa: F403 (it is fine)


CNtlTSEntity = object  # forward declaration (python: "what is a forward declaration")


#
# Receiver


class CNtlTSRecv(CNtlTSUIObject):
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, pEntity, pParam) -> "NTL_TSRESULT": ...


# #endif
