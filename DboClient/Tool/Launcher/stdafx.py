# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/stdafx.cpp` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : 표준 포함 파일만 들어 있는 소스 파일입니다.
# Launcher.pch는 미리 컴파일된 헤더가 됩니다.
# stdafx.obj에는 미리 컴파일된 형식 정보가 포함됩니다.

from stdafx import *  # noqa: F403 (it is fine)
