# -*- coding: utf-8 -*-
"""
DboClient/Client/Addin/DboAddinManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Addin/DboAddinManager.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from ceventhandler import *  # noqa: F403 (it is fine)

#/ Addin 라이브러리들을 관리하는 클래스
#/ 현재는 스크린샷을 위한 Devil을 관리한다.
class CDBOAddinManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def ShutDown(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> None: ...

    def OnEventScreenShot(self, pMsg) -> None: ...  #/< 스크린샷 찍은후에 파일 변경 처리

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CDBOAddinManager" = None
