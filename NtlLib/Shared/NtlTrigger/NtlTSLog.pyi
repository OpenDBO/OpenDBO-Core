# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSLog.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSLOG_H_  (preprocessor? i barely know her)
_NTL_TSLOG_H_ = True


#
# Log
# TS에서 발생하는 로고를 게임쪽에서 사용하기 위해서는
# 아래 클래스를 상속해야서 구현 후, 전역 함수 Register를 통해 등록해야 함
# 상속 받아 구현한 로고 객체는 사용 완료 후 반드시 Unregister를 통해 제거 해야 함


class CNtlTSLog:
    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum5973(IntEnum):
        LOG_MAX_BUFFER = 2048

    # Static variables
    # protected:  (we are all consenting adults here)
    self.s_pLog: "CNtlTSLog" = None
    self.s_szStrBuf = [None] * LOG_MAX_BUFFER  # was char[LOG_MAX_BUFFER]

    # Static methods
    # public:  (we are all consenting adults here)
    def Register(self, pLog) -> None: ...
    def Unregister(self) -> None: ...
    def Log(self, pFormat, *args) -> None: ...

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self):
        return

    # Implementations
    # protected:  (we are all consenting adults here)
    def OnLogEvent(self, pLog) -> None: ...


# #endif
