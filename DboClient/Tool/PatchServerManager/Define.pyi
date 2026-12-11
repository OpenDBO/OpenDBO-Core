# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/Define.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/Define.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_DEFINE_H_  (preprocessor? i barely know her)
_NTL_DEFINE_H_ = True


# Error code
PS_ERROR_CODE_SUCCESS = (0)
PS_ERROR_CODE_USER_BREAK = (1)
PS_ERROR_CODE_SYSTEM_ERROR = (2)
PS_ERROR_CODE_UPDATE_DATA_MNG_ERROR = (3)


# File name
PS_PSMNG_CONFIG_FILE_NAME = (_T("PSMngConfg.XML"))


# #endif
