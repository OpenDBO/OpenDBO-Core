# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/NtlNaviViewer/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/NtlNaviViewer/stdafx.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : 표준 포함 파일만 들어 있는 소스 파일입니다.
# NtlNaviViewer.pch는 미리 컴파일된 헤더가 됩니다.
# stdafx.obj에는 미리 컴파일된 형식 정보가 포함됩니다.

from stdafx import *  # noqa: F403 (it is fine)

# TODO: 필요한 추가 헤더는
# 이 파일이 아닌 STDAFX.H에서 참조합니다.
