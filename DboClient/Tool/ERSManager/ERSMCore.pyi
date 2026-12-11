# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSManager/ERSMCore.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSManager/ERSMCore.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

def NCDeclareSGT(arg0): ...

#
# \ingroup ERSManager
# \brief ERSManager의 메인 처리를 하는 Core 클래스
# \date 2007-01-26
# \author agebreak
class ERSMCore:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...  #/< 초기화 작업을 수행한다.
    def Destroy(self) -> None: ...  #/< 마무리 작업을 수행한다.
    def Run(self) -> None: ...  #/< 스레드를 생성하여, 작업을 수행한다.
