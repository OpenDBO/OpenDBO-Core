# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Expat/xmltchar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Expat/xmltchar.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifdef XML_UNICODE  (preprocessor? i barely know her)
# #ifndef XML_UNICODE_WCHAR_T
# #error xmlwf requires a 16-bit Unicode-compatible wchar_t
# #endif
T = lambda x: L ## x
ftprintf = fwprintf
tfopen = _wfopen
fputts = fputws
puttc = putwc
tcscmp = wcscmp
tcscpy = wcscpy
tcscat = wcscat
tcschr = wcschr
tcsrchr = wcsrchr
tcslen = wcslen
tperror = _wperror
topen = _wopen
tmain = wmain
tremove = _wremove
# #else /* not XML_UNICODE */
T = lambda x: x
ftprintf = fprintf
tfopen = fopen
fputts = fputs
puttc = putc
tcscmp = strcmp
tcscpy = strcpy
tcscat = strcat
tcschr = strchr
tcsrchr = strrchr
tcslen = strlen
tperror = perror
topen = open
tmain = main
tremove = remove
# #endif /* not XML_UNICODE */
