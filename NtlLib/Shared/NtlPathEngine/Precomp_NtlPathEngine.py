# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Precomp_NtlPathEngine.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Precomp_NtlPathEngine.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : 표준 포함 파일만 들어 있는 소스 파일입니다.
# NtlPathEngine.pch는 미리 컴파일된 헤더가 됩니다.
# stdafx.obj에는 미리 컴파일된 형식 정보가 포함됩니다.

from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)

# TODO: 필요한 추가 헤더는
# 이 파일이 아닌 STDAFX.H에서 참조합니다.
