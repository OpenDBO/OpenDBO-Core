# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedString.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CFixedString.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedString.h
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___C_FIXED_STRING_H___  (preprocessor? i barely know her)
___C_FIXED_STRING_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------


#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from CFixedStringA import *  # noqa: F403 (it is fine)
from CFixedStringW import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Type Definition Table
    #-----------------------------------------------------------------------------

    # #ifdef _UNICODE
    CFixedString = CFixedStringW
    # #else //_UNICODE
    CFixedString = CFixedStringA
    # #endif //_UNICODE


    #-----------------------------------------------------------------------------
    # Macro, Inline & Template Function Table
    #-----------------------------------------------------------------------------

    def END_NAMESPACE(str):
        pass  # TODO(snake): port the rest of this

        # #endif //___C_FIXED_STRING_H___

        #*****************************************************************************
        #
        # End of File : CFixedString.h
        #
        #*****************************************************************************
