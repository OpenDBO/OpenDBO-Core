# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLResource.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLResource.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLResouce.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 21
# Abstract		: Presentation layer resource base class
#
# Desc         :
# Adjust		: HuunSuk, Jang(2005. 7 29)
# - dictory type 변수/함수 추가.
#

# #ifndef __NTL_PLRESOURCE_H__  (preprocessor? i barely know her)
__NTL_PLRESOURCE_H__ = True

import list  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rtanim  # surely this is on PyPI

#
# \ingroup NtlPresentation
# RenderWare resource wrapping class이다.
# RenderWare에서는 clump 와 atomic data는 clone을 할 수 있는데,
# resource의 일관성 있는 관리를 위하여 같은 이름의 data를 사용할 경우 reference count를 사용하였으며,
# clone resource일 경우에는 original CNtlPLResource에 clone list로 CNtlPLReseource를 link 하는 방식을 선택하였다.

class CNtlPLResource:
    # private:  (we are all consenting adults here)

    self.m_strName: "str" = None
    /**< String describing the resource name */
    self.m_uiType: "int" = None
    /**< id describing the resource type */
    self.m_pData: "void" = None
    /**< Pointer to resource */
    self.m_uiRefCount: "int" = None
    /**< Reference count used to lock the resource */
    self.m_bClone: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_uiType = 0
        m_uiRefCount = 0
        m_pData = None
        m_bClone = False
    def __del__(self):
        pass

    #
    # Set the name of the resource, managed by this CResource object.
    #
    # \param pName A string containing the name of the resource.
    def SetName(self, pName) -> None:
        m_strName = pName

    #
    # Set the type of the resource, managed by this CResource object.
    #
    # \param pType A unsigned int containing the type of the resource.
    def SetType(self, uiType) -> None:
        m_uiType = uiType

    #
    # Set resource pointer to the resource, managed by this CResource object.
    #
    # \param bClone renderware resource clone flag
    def SetClone(self, bClone) -> None:
        m_bClone = bClone

    #
    # Set resource pointer to the resource, managed by this CResource object.
    #
    # \param pResource A pointer to the resource
    def SetData(self, pData) -> None:
        m_pData = pData

    #
    # refcount of the resource, increment.
    def AddRef(self) -> None:
        m_uiRefCount += 1

    #
    # refcount of the resource, decrement.
    def ReleaseRef(self) -> None:
        if(m_uiRefCount > 0) m_uiRefCount -= 1

    #
    # Get the name of the resource, managed by this CResource object.
    #
    # \return A string containing the type of the resource.
    def GetName(self) -> "char":
        return m_strName.c_str()

    #
    # Get the type of the resource, managed by this CResource object.
    #
    # \return A unsigned int containing the type of the resource.
    def GetType(self) -> "int":
        return m_uiType

    #
    # Get the type of the resource, managed by this CResource object.
    #
    # \return clone flag the renderware resource.

    def GetClone(self) -> "bool":
        return m_bClone

    #
    # Get resource pointer to the resource, managed by this CResource object.
    #
    # \return A pointer to the resource
    def GetData(self) -> None:
        return m_pData

    #
    # Get the lock refcount of the resource, managed by this CResource object.
    #
    # \return The lock refcount of this resource
    def GetRefCount(self) -> "int":
        return m_uiRefCount

    #
    # RpWorld pointer로 casting 한다.
    def GetWorld(self) -> "RpWorld":
        return RpWorld(void(m_pData))

    #
    # RpClump pointer로 casting 한다.
    def GetClump(self) -> "RpClump":
        return RpClump(void(m_pData))

    #
    # RpAtomic pointer로 casting 한다.
    def GetAtomic(self) -> "RpAtomic":
        return RpAtomic(void(m_pData))

    #
    # RtAnimAnimation pointer로 casting 한다.
    def GetAnimation(self) -> "RtAnimAnimation":
        return RtAnimAnimation(void(m_pData))


# #endif
