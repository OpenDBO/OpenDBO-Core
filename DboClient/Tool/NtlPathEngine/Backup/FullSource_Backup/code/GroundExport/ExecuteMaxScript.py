# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ExecuteMaxScript.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ExecuteMaxScript.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from ExecuteMaxScript import *  # noqa: F403 (it is fine)

import max  # surely this is on PyPI
import utilapi  # surely this is on PyPI
import maxscrpt.maxscrpt  # surely this is on PyPI
import maxscrpt.parser  # surely this is on PyPI

def ExecuteMaxScript(ip, command) -> "bool":
    result = True
    init_thread_locals()
    four_typed_value_locals(Parser* parser,Value* code,Value* result,StringStream* source)

    vl.parser = Parser (thread_local(current_stdout))
    vl.source = StringStream (command)
    vl.source.log_to(thread_local(current_stdout))

    save_current_frames()

    try:
        ip.RedrawViews(ip.GetTime(),REDRAW_BEGIN)

        vl.source.flush_whitespace()

        vl.code = vl.parser.compile_all(vl.source)
        vl.result = vl.code.eval()
        vl.result.print()

        vl.source.flush_whitespace()
        vl.source.close()

        ip.RedrawViews(ip.GetTime(),REDRAW_END)
    except Exception:  # was catch(...)
        restore_current_frames()
        result=False
        vl.source.close()

    pop_value_locals()

    return result
