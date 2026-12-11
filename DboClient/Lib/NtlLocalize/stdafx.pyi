# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlLocalize/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlLocalize/stdafx.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : 자주 사용하지만 자주 변경되지는 않는
# 표준 시스템 포함 파일 및 프로젝트 관련 포함 파일이
# 들어 있는 포함 파일입니다.
#

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI

WIN32_LEAN_AND_MEAN = // 거의 사용되지 않는 내용은 Windows 헤더에서 제외합니다.



# TODO: 프로그램에 필요한 추가 헤더는 여기에서 참조합니다.
