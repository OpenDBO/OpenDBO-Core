# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/LokiExport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/LokiExport.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# The Loki Library
# Copyright (c) 2006 by Peter K?mel
# Permission to use, copy, modify, distribute and sell this software for any
#     purpose is hereby granted without fee, provided that the above copyright
#     notice appear in all copies and that both that copyright notice and this
#     permission notice appear in supporting documentation.
# The author makes no representations about the
#     suitability of this software for any purpose. It is provided "as is"
#     without express or implied warranty.
#//////////////////////////////////////////////////////////////////////////////
# #ifndef LOKI_LOKIEXPORT_INC_  (preprocessor? i barely know her)
LOKI_LOKIEXPORT_INC_ = True

# $Id: LokiExport.h 748 2006-10-17 19:49:08Z syntheticpp $


# #ifdef __GNUC__

# #ifdef _HAVE_GCC_VISIBILITY
LOKI_EXPORT_SPEC = __attribute__ ((visibility("default")))
LOKI_IMPORT_SPEC = True
# #else
LOKI_EXPORT_SPEC = True
LOKI_IMPORT_SPEC = True
# #endif

# #else

# #ifdef _WIN32
LOKI_EXPORT_SPEC = __declspec(dllexport)
LOKI_IMPORT_SPEC = __declspec(dllimport)
# #else
LOKI_EXPORT_SPEC = True
LOKI_IMPORT_SPEC = True
# #endif

# #endif


# #if (defined(LOKI_MAKE_DLL) && defined(LOKI_DLL)) || \
(defined(LOKI_MAKE_DLL) and defined(LOKI_STATIC)) or \
(defined(LOKI_DLL) and defined(LOKI_STATIC))
# #error export macro error: you could not build AND use the library
# #endif

# #ifdef LOKI_MAKE_DLL
LOKI_EXPORT = LOKI_EXPORT_SPEC
# #endif

# #ifdef LOKI_DLL
LOKI_EXPORT = LOKI_IMPORT_SPEC
# #endif

# #ifdef LOKI_STATIC
LOKI_EXPORT = True
# #endif

# #if !defined(LOKI_EXPORT) && !defined(EXPLICIT_EXPORT)
LOKI_EXPORT = True
# #endif

# #ifndef LOKI_EXPORT
# #error export macro error: LOKI_EXPORT was not defined, disable EXPLICIT_EXPORT or define a export specification
# #endif


# #endif // end file guardian
