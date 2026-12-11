# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSceneManagerFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSceneManagerFactory.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLSceneManagerFactroy.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 01
# Abstract		: Presentation scene manager factroy class
#
# Desc         :
#

# #ifndef __NTL_PLSCENEMANAGER_FACTROY_H__  (preprocessor? i barely know her)
__NTL_PLSCENEMANAGER_FACTROY_H__ = True

CNtlPLSceneManager = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlPresentation
#
#

class CNtlPLSceneManagerFactory:
    # private:  (we are all consenting adults here)

    self.m_pSceneManager: "CNtlPLSceneManager" = None
    /**< active된 scene manager instance pointer */

    # public:  (we are all consenting adults here)

    #
    # scene manager instance를 얻어오는 함수.
    #
    # \return scene manager instance pointer를 리턴.
    def GetInstance(self) -> "CNtlPLSceneManager": ...

    #
    # active된 scene manager pointer를 등록한다.
    #
    # \param scene manager pointer.
    def ActiveSceneManager(self, pSceneManager) -> None: ...


# #endif
