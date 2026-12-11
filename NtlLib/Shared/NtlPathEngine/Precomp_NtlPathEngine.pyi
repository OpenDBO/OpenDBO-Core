# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Precomp_NtlPathEngine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Precomp_NtlPathEngine.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PRECOMPILE_NTLPATHENGINE_H_  (preprocessor? i barely know her)
_PRECOMPILE_NTLPATHENGINE_H_ = True

# pragma once: Python only imports a module once, so this is now a feature


WIN32_LEAN_AND_MEAN = // 거의 사용되지 않는 내용은 Windows 헤더에서 제외합니다.

import windows  # surely this is on PyPI
import windef  # surely this is on PyPI
import math  # surely this is on PyPI

import list  # surely this is on PyPI
import vector  # surely this is on PyPI
import map  # surely this is on PyPI
import string  # surely this is on PyPI
import algorithm  # surely this is on PyPI

from ..PathEngine.i_pathengine import *  # noqa: F403 (it is fine)
from ..Source.NtlPathEngineDef import *  # noqa: F403 (it is fine)

# TODO: 프로그램에 필요한 추가 헤더는 여기에서 참조합니다.

# #endif
