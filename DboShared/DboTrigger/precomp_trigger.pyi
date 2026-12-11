# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/precomp_trigger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/precomp_trigger.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PRECOMP_TRIGGER_H_  (preprocessor? i barely know her)
_PRECOMP_TRIGGER_H_ = True


import windows  # surely this is on PyPI
from NtlQuest import *  # noqa: F403 (it is fine)


# #endif
