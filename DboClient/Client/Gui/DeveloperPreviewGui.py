# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DeveloperPreviewGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DeveloperPreviewGui.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DeveloperPreviewGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# cleint
from DialogManager import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CDeveloperPreviewGui::Create" )

    if not CNtlPLGui.Create("gui\\DeveloperPreview.rsr", "gui\\DeveloperPreview.srf", "gui\\DeveloperPreview.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_FLASH_PROLOG)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDeveloperPreviewGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDeveloperPreviewGui::HandleEvents")

    NTL_RETURNVOID()
