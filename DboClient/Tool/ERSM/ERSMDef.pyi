# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/ERSMDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSM/ERSMDef.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CONFIG_FILE_NAME = "ERSMConfig.xml"

ERSM_ID_FILE_NAME = "DboErrorInfo.xml" ///< DBO의 유저ID 정보를 가지고 있는 로그 파일이름

RCAST = reinterpret_cast
CCAST = const_cast

ERSM_BUF_SIZE = 64 ///< 기본 버퍼 사이즈
ERSM_FILE_BUF_SIZE = 4096 ///< 파일 버퍼 사이즈

ERSM_NODE_USER_ID = "EXTRA_ERROR_INFO/USER_ID" ///< 유저 ID가 담겨있는 노드
