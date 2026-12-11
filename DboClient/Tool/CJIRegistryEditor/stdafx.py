# -*- coding: utf-8 -*-
"""
DboClient/Tool/CJIRegistryEditor/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/CJIRegistryEditor/stdafx.cpp` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : 표준 포함 파일만 들어 있는 소스 파일입니다.
# CJIRegistryEditor.pch는 미리 컴파일된 헤더가 됩니다.
# stdafx.obj에는 미리 컴파일된 형식 정보가 포함됩니다.

from stdafx import *  # noqa: F403 (it is fine)
