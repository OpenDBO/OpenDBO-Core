# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceLineSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceLineSystem.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlResourceImVertexSystem import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# \brief 라인(두께를 가진 선) 이펙트를 만들기 위한 리소스 클래스
# \date 2006-09-21
# \author agebreak
class CNtlResourceLineSystem(CNtlResourceImVertexSystem):
    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...  #/< 파일로부터 데이터를 로드한다.

    # public:  (we are all consenting adults here)
    self.m_EmitterStandard: "SNtlLineEmitterStandard" = None  #/< Line System의 기본 속성값들

    self.m_EmitterSphere: "SNtlPrtStdEmitterPrtSphere" = None  #/< Sphere Emitter
    self.m_EmitterPrtRotate: "SNtlPrtStdEmitterPrtRotate" = None  #/< Rotate Emitter
    self.m_EmitterPrtMultiRotate: "SNtlAdvMultiRotateEmitter" = None  #/< Multi Rotate
