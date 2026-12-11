# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSMain.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSMain.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSMAIN_H_  (preprocessor? i barely know her)
_NTL_TSMAIN_H_ = True


from NtlTSUIObject import *  # noqa: F403 (it is fine)


CNtlTSTrigger = object  # forward declaration (python: "what is a forward declaration")


#
# Trigger system main


class CNtlTSMain(CNtlTSUIObject):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_TLIST = dict
    mapdef_TLIST_IT = mapdef_TLIST.iterator
    mapdef_TLISTC_CIT = mapdef_TLIST.const_iterator

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


# #endif
