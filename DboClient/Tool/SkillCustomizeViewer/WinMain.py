# -*- coding: utf-8 -*-
"""
DboClient/Tool/SkillCustomizeViewer/WinMain.py

Python module, lovingly hand-ported from `DboClient/Tool/SkillCustomizeViewer/WinMain.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_scviewer import *  # noqa: F403 (it is fine)
from SCViewerApplication import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def WinMain(hInstance, hPrevInstance, lpCmdLine, nCmdShow) -> "int APIENTRY":
    app: "CGuiDevApplication" = None

    app.Init()
    if not app.Create(hInstance, 0, 0, 1024, 768, False):
        NTL_ASSERTE("Application create failed!!!")
        return 1

    app.MessagePump()
    app.Destroy()

    return 0
