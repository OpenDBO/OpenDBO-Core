# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProxyDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProxyDef.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobProxy.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 4. 26
# Abstract		: Simulation object proxy base class
#
# Desc         :
#


# #ifndef __NTL_SOB_PROXY_DEF_H__  (preprocessor? i barely know her)
__NTL_SOB_PROXY_DEF_H__ = True




CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntityAlphaWeightBlend = object  # forward declaration (python: "what is a forward declaration")
CNtlSob = object  # forward declaration (python: "what is a forward declaration")

CNtlSobProxySystemEffect = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffectAlphaBlend = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffectColor = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffectColorFlickering = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffectScale = object  # forward declaration (python: "what is a forward declaration")

# proxy component type
NTL_SLPROXY_COMP_EQUIP_ITEM = 0x00000001

NTL_TARGET_MARK_OFFSET = 1.0
NTL_ATTACK_MARK_OFFSET = 1.0
NTL_QUEST_MARK_OFFSET = 1.0

NTL_NAMEBOX_OFFSET = 0.5
NTL_DAMAGEBOX_OFFSET = 0.2

NTL_INK_THICKNESS = 1.2

NTL_SHADOW_GRAY_MIN = 175
NTL_SHADOW_GRAY_MAX = 200

# proxy system flag
NTL_PROXYSYSTEM_NOT_VISIBLE = 0x00000001 // GM은 다른 player에게 안보일 경우 쓰인다.
NTL_PROXYSYSTEM_LP_VISIBLE = 0x00000002 // LP GUI on/off


# #endif
