# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMerchantItemAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMerchantItemAttr.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobMerchantItem.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 8. 1
# Abstract		: Simulation Merchant Item object attribute
#
# Desc         :
#


# #ifndef __NTL_SOB_MERCHANT_ITEM_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_MERCHANT_ITEM_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobMerchantAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_pMerchantTbl: "sMERCHANT_TBLDAT" = None
    /** Merchant Item table data pointer */

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_NPC)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def GetMerchantTbl(self) -> "sMERCHANT_TBLDAT": ...

    def GetTabName(self) -> "WCHAR": ...  #/< 물품들의 분류명( ex : 의복, 무기 ....)

# #endif
