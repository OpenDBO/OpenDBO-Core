# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/precomp_navi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/precomp_navi.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PRECOMP_NAVI_H_  (preprocessor? i barely know her)
_PRECOMP_NAVI_H_ = True


_SILENCE_STDEXT_HASH_DEPRECATION_WARNINGS = 1
WIN32_LEAN_AND_MEAN = True


import windows  # surely this is on PyPI
import math  # surely this is on PyPI
import list  # surely this is on PyPI
import vector  # surely this is on PyPI
import map  # surely this is on PyPI
import string  # surely this is on PyPI
import unordered_map  # surely this is on PyPI
import algorithm  # surely this is on PyPI

from NtlNaviDataMng import *  # noqa: F403 (it is fine)

from ..PathEngine.i_pathengine import *  # noqa: F403 (it is fine)
from NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)


# #endif
