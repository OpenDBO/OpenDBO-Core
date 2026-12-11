# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSAgency.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSAgency.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSAGENCY_H_  (preprocessor? i barely know her)
_NTL_TSAGENCY_H_ = True


from NtlTSUIObject import *  # noqa: F403 (it is fine)


#
# Agency


class CNtlTSAgency(CNtlTSUIObject):
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self): ...


# #endif
