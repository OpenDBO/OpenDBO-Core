# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/memoryhandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/memoryhandler.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDebug.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 08. 09
# Abstract		: memory handler
#
# Desc         :
#

# #ifndef __RWSMEMORY_H_  (preprocessor? i barely know her)
__RWSMEMORY_H_ = True

RWS_NEW = new

RWS_DELETE = lambda  p : if ( p ) { del p; p = None; }
RWS_ARRAY_DELETE = lambda  p : if ( p ) { del p; p = None; }


# #endif      /* _RWSMEMORY_H_ */
