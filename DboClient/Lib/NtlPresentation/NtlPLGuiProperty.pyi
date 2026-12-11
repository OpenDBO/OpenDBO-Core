# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGuiProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGuiProperty.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLGuiProperty.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 22
# Abstract		: Presentation layer gui property class
#
# Desc         :
#

# #ifndef __NTL_PLGUI_PROPERTY_H__  (preprocessor? i barely know her)
__NTL_PLGUI_PROPERTY_H__ = True

import string  # surely this is on PyPI
from NtlPLProperty import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# CNtlPLGui에 해당하는 property class이다.
# property data는 xml file로 작성되어져 있다.
#

class CNtlPLGuiProperty(CNtlPLProperty):
    # public:  (we are all consenting adults here)

    self.m_strVer: "int" = None
    /* gui property file version **/
    self.m_strScriptPath: "str" = None
    /* gui script path name **/
    self.m_strTexPath: "str" = None
    /* gui texture file의 path name **/

    self.m_strResFile: "str" = None
    /* gui resource script file name **/
    self.m_strSurFile: "str" = None
    /* gui surface script file name **/
    self.m_strCompFile: "str" = None
    /* gui component script file name **/

    # public:  (we are all consenting adults here)

    #
    # Default constructor for Presentation object property
    #
    def __init__(self): ...

    #
    # destructor for Presentation object property
    #
    def __del__(self): ...

    #
    # xml file로부터 object property data를 loading하는 함수
    # \param pDoc는 xml wrapping class pointer.
    # \param pNod는 유효한 xml node.
    #
    def Load(self, pDoc, pNode) -> "RwBool": ...

    #
    # xml file로 object property data를 save하는 함수
    # \param pDoc는 xml wrapping class pointer.
    # \param pNod는 유효한 xml node.
    #
    def Save(self, pDoc, pNode) -> "RwBool": ...


# #endif
