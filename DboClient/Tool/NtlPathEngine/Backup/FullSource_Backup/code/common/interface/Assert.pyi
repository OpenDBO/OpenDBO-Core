# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/Assert.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/Assert.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ASSERT_INCLUDED  (preprocessor? i barely know her)
ASSERT_INCLUDED = True

def HandleAssertion(char, tSigned32, char) -> "bool": ...
def FullAssertsOn() -> "bool": ...
def ReportInterfaceCheckFailure(char, tSigned32, char) -> "bool": ...

# #ifdef PATHENGINE_FULL_RELEASE
INTERFACE_ASSERT = lambda expr: do{}while(0)
INTERFACE_CHECK = lambda expr,comment: do{}while(0)
assertR = lambda expr: do{}while(0)
# #else
INTERFACE_ASSERT = lambda expr: do{static bool on = True; if(on and not (expr)) on = ReportInterfaceCheckFailure(__FILE__,__LINE__,#expr);}while(0)
INTERFACE_CHECK = lambda expr,comment: do{static bool on = True; if(on and not (expr)) on = ReportInterfaceCheckFailure(__FILE__,__LINE__,comment);}while(0)
assertR = lambda expr: do{static bool on = True;if(on and not (expr)) on = HandleAssertion(__FILE__,__LINE__,#expr);}while(0)
# #endif

# #ifdef ASSERTIONS_ON
assertF = lambda expr: do{if(FullAssertsOn() and not (expr)) HandleAssertion(__FILE__,__LINE__,#expr);}while(0)
assertD = lambda expr: assertR(expr)
invalid = lambda : do{static bool on=True; ifon = HandleAssertion(__FILE__,__LINE__,"<invalid>");}while(0)
# #else
assertF = lambda expr: do{}while(0)
assertD = lambda expr: do{}while(0)
invalid = lambda : do{}while(0)
# #endif

assertC = lambda expr: do{typedef char tCompileTimeAssert[(expr)?1:-1];assertD(expr);}while(0)

# #endif
