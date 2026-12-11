# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/precomp_trigger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/precomp_trigger.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PRECOMP_TRIGGER_H_  (preprocessor? i barely know her)
_PRECOMP_TRIGGER_H_ = True


import windows  # surely this is on PyPI
import assert  # surely this is on PyPI

import string  # surely this is on PyPI
import vector  # surely this is on PyPI
import deque  # surely this is on PyPI
import map  # surely this is on PyPI
import stack  # surely this is on PyPI
import algorithm  # surely this is on PyPI


# #endif
