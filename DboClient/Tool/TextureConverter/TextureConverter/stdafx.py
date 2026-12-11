# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureConverter/TextureConverter/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/TextureConverter/TextureConverter/stdafx.cpp` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : 표준 포함 파일을 포함하는 소스 파일입니다.
# TextureConverter.pch는 미리 컴파일된 헤더가 됩니다.
# stdafx.obj는 미리 컴파일된 형식 정보를 포함합니다.

from stdafx import *  # noqa: F403 (it is fine)
