# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSControlObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSControlObject.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCONTROLOBJECT_H_  (preprocessor? i barely know her)
_NTL_TSCONTROLOBJECT_H_ = True


from NtlTSRTTI import *  # noqa: F403 (it is fine)
from NtlTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Control object


class CNtlTSControlObject:
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self):
        return


# #endif
