# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/rwdbgerr.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/rwdbgerr.c` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# defgroup rwcore RwCore
#
# Debug handling
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Criterion Software Ltd.
#

#
# Includes

import stdarg  # surely this is on PyPI
import stddef  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

# #include <rwcore.h>
from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)

# #ifdef RWDEBUG  (preprocessor? i barely know her)

#
# Defines

rwvsprintf = RWSRCGLOBAL(stringFuncs).vecVsprintf
rwstrcpy = RWSRCGLOBAL(stringFuncs).vecStrcpy
rwstrcat = RWSRCGLOBAL(stringFuncs).vecStrcat
rwstrlen = RWSRCGLOBAL(stringFuncs).vecStrlen

#
# Local (static) Globals

# The strings used in the debug error reporting are derived from the
# .def files

RWECODE = lambda a,b: RWSTRING(b),

const: "static" = None
RwChar *rw_err_str[] =
    from errcore.def import *  # noqa: F403 (it is fine)

# #undef RWECODE
RWECODE = lambda a,b: RWSTRING(#a),

static const RwChar *rw_err_cstr[] =
    from errcore.def import *  # noqa: F403 (it is fine)

# #undef RWECODE

dberr = [None] * 512  # was RwChar[512]

RwChar *
_rwdb_errcore(RwInt32 code,...)
    ap: "va_list" = None

    # #if (0)
    RWFUNCTION(RWSTRING("_rwdb_errcore"))
    # #endif /* (0) */

    va_start(ap, code)

    rwstrcpy(dberr, rw_err_cstr[code])
    rwstrcat(dberr, RWSTRING(" : "))
    rwvsprintf(dberr[rwstrlen(dberr)], rw_err_str[code], ap)
    va_end(ap)
    return dberr
# #endif /* RWDEBUG */
