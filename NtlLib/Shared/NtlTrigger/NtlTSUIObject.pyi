# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSUIObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSUIObject.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSUIOBJECT_H_  (preprocessor? i barely know her)
_NTL_TSUIOBJECT_H_ = True


from NtlTSRTTI import *  # noqa: F403 (it is fine)
from NtlTSCoreDefine import *  # noqa: F403 (it is fine)


#
# UI object


class CNtlTSUIObject:
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self):
        return


# #endif
