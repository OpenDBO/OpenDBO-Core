# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrFactory.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCRFACTORY_H_  (preprocessor? i barely know her)
_NTL_TSSCRFACTORY_H_ = True


CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrFactoryType = object  # forward declaration (python: "what is a forward declaration")


#
# Script factory
# Script 를 통해서 객체를 자동생성하기 위해서는 아래 클래스를 상속받아 Factory 클래스를 구현해야 함


class CNtlTSScrFactory:
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    # 생성하고자 하는 클래스 이름을 파라미터로 입력하면,
    # 해당 클래스를 생성할 수 있는 FactoryType이 리턴된다
    @abstractmethod
    def GetFactoryType(self, strClassName) -> "CNtlTSScrFactoryType": ...

    @abstractmethod
    def CreateObj(self, strTypeName) -> "CNtlTSScrObject": ...
    @abstractmethod
    def DeleteObj(self, pObj) -> None: ...


# #endif
