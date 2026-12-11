# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrFactoryType.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCRFACTORYTYPE_H_  (preprocessor? i barely know her)
_NTL_TSSCRFACTORYTYPE_H_ = True


CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")


#
# Script factory type
# Script를 통해 자동 생성되기 위해서는 아래 클래스를 상속받아 Factory type 클래스를 구현해야 함
#
# ( 주의 )
# 스크립트를 통해서 런타임 시 객체 생성을 지원하기 위해서는 CNtlTSScrFactoryType 을 상속받는 클래스에서
# 반드시 TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE 를 선언 해야 함


# 생성하고자 하는 오브젝트의 클래스 이름을 파라미터로 입력 한다
NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE = lambda  classname : None
\
def OBJ_CLASS_NAME() -> "char":
    return classname.RTTI.GetClassName()


class CNtlTSScrFactoryType:
    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sPROPERTY_TYPE:
        # Declaration
        class eDATA_TYPE(IntEnum):
            eDATA_TYPE_INVALID = auto()

            eDATA_TYPE_STRING = auto()
            eDATA_TYPE_BOOL = auto()
            eDATA_TYPE_NUMBER = auto()

        def __init__(self, eDATA_TYPE_INVALID):
            return

        # Member variables
        self.eType: "eDATA_TYPE" = None
    hashdef_PropertyList = dict

    @dataclass  # was a struct
    class sPROPERTY_INFO:
        self.pstrPropertyName: "str" = None
        self.pstPropertyType: "sPROPERTY_TYPE" = None

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_stPropertyInfo: "sPROPERTY_INFO" = None
    self.m_defPropertyList: "hashdef_PropertyList" = None
    self.m_itPropertyList: "hashdef_PropertyList.iterator" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def BeginProperty(self) -> "sPROPERTY_INFO": ...
    def NextProperty(self) -> "sPROPERTY_INFO": ...

    def HasProperty(self, strPropertyName) -> "bool": ...
    def GetPropertyType(self, strPropertyName) -> "sPROPERTY_TYPE.eDATA_TYPE": ...

    @abstractmethod
    def CreateObj(self) -> "CNtlTSScrObject": ...
    @abstractmethod
    def DeleteObj(self, pObj) -> None: ...


def BeginProperty(self) -> "CNtlTSScrFactoryType.sPROPERTY_INFO":
    if m_defPropertyList.empty():
        return 0
    m_itPropertyList = m_defPropertyList.begin()

    m_stPropertyInfo.pstrPropertyName = m_itPropertyList.first
    m_stPropertyInfo.pstPropertyType = m_itPropertyList.second

    return &m_stPropertyInfo

def NextProperty(self) -> "CNtlTSScrFactoryType.sPROPERTY_INFO":
    m_itPropertyList += 1
    if m_itPropertyList == m_defPropertyList.end():
        return 0

    m_stPropertyInfo.pstrPropertyName = m_itPropertyList.first
    m_stPropertyInfo.pstPropertyType = m_itPropertyList.second

    return &m_stPropertyInfo

def HasProperty(self, strPropertyName) -> "bool":
    return ( m_defPropertyList.find( strPropertyName ) != m_defPropertyList.end() )

def GetPropertyType(self, strPropertyName) -> "CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE":
    it = m_defPropertyList.find( strPropertyName )
    if it == m_defPropertyList.end():
        return sPROPERTY_TYPE.eDATA_TYPE_INVALID
    return it.second.eType


# #endif
