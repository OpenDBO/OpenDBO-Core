# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/MD5ChekSumErrCode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/MD5ChekSumErrCode.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#/ 체크섬 클래스 에러 코드
CHECKSUM_SUCCESS = 0
CHECKSUM_NOT_CREATE_CHEKSUMFILE = 301 ///< 체크섬 파일을 생성할 수 없음
CHECKSUM_FAILED_TO_OPEN_FILE = 302 ///< 타겟 파일을 열 수 없음
CHECKSUM_FAILED_TO_READ_FILE = 303 ///< 타겟 파일을 읽을 수 없음
CHECKSUM_FAILED_TO_OPEN_MD5 = 304 ///< MD5 체크섬 리스트 파일을 열수 없음
CHECKSUM_FAILED_WRONG_CHECKSUM = 305 ///< 체크섬 결과가 다름
CHECKSUM_SYSTEM_ERROR = 306 ///<
CHECKSUM_USER_BREAK = 307 ///<
