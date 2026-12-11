# -*- coding: utf-8 -*-
"""
DboClient/Tool/AutoPatchTool/AutoPatchLog.py

Python module, lovingly hand-ported from `DboClient/Tool/AutoPatchTool/AutoPatchLog.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from AutoPatchLog import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Out(self, pFileName, Log) -> None:
    fp: "FILE" = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    if fopen_s(fp, pFileName, "a+") != 0:
        return
    # #else
    fp = fopen(pFileName, "wt")
    if m_pFile == None:
        return
    # #endif

    # 현재 시간을 저장한다.
    time: "tm" = None
    long_time: "__time64_t" = None
    _time64( long_time )
    _localtime64_s( time, long_time )

    fprintf(fp, "[%d/%d %d:%d] ", time.tm_mon + 1, time.tm_mday, time.tm_hour, time.tm_min)
    fwrite(Log, 1, strlen(Log), fp)
    fprintf(fp, "\n")

    fclose(fp)
