# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/Containers/i_SwapOutSubscriber.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/Containers/i_SwapOutSubscriber.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_SWAP_OUT_SUBSCRIBER  (preprocessor? i barely know her)
I_SWAP_OUT_SUBSCRIBER = True

class iSwapOutSubscriber:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    @abstractmethod
    def swapOut(self, index) -> None: ...
    @abstractmethod
    def pushBack(self) -> None: ...

# #endif
