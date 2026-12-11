# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEntityFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEntityFactory.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEntityFactory.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer entity factory class
#
# Desc         :
#


# #ifndef __NTL_PLENTITY_FACTORY_H__  (preprocessor? i barely know her)
__NTL_PLENTITY_FACTORY_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# entity 생성 및 소멸을 담당하는 factory class.
# presentation의 모든 entity의 생성 및 소멸은 factory 방식을 사용한다.
#

class CNtlPLEntityFactory:
    # public:  (we are all consenting adults here)

    #
    # entity를 생성하는 함수.
    # \param pEntityName 생성할 entity name.
    # \retrun 생성에 성공하면 entity pointer, 실패하면 NULL를 리턴한다.
    # \see DeleteEntity
    def CreateEntity(self, eType, _pParam) -> "CNtlPLEntity": ...

    #
    # entity를 소멸하는 함수.
    # \param pEntity 소멸할 entity pointer.
    # \see CreateEntity
    def DeleteEntity(self, pEntity) -> None: ...


# #endif
