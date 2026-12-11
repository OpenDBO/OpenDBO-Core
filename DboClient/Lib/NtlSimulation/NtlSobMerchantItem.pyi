# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMerchantItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMerchantItem.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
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
# Abstract		: Simulation Merchant item object
#
# Desc         :
#

# #ifndef __NTL_SOB_MERCHANT_ITEM_H__  (preprocessor? i barely know her)
__NTL_SOB_MERCHANT_ITEM_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

class CNtlSobMerchantItem(CNtlSob):
    #DECLEAR_MEMORY_POOL(CNtlSobMerchantItem, NTL_DEFAULT_MEMORY_POOL)

    # protected:  (we are all consenting adults here)


    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    def HandleEvents(self, pMsg) -> None:
        pass

# #endif
