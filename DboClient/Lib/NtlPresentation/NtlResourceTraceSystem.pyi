# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceTraceSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceTraceSystem.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlResourceImVertexSystem import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# \brief 궤적(Trace) 이펙트를 만들기 위한 리소스 클래스
# \date 2006-09-14
# \author agebreak
class CNtlResourceTraceSystem(CNtlResourceImVertexSystem):
    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...  #/< 파일로 부터 데이터를 로드한다.

    # public:  (we are all consenting adults here)
    # 프로퍼티 속성들
    self.m_nMaxFrameCount: "RwInt32" = None  #/< 궤적을 그릴 최대 프레임 개수. 정확히는 면의 개수. 버텍스는 이값의 2배로 생성된다. (위아래 짝). 1프레임에 하나씩 위아래짝 라인이 그려진다.

    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
