# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationTileGeneratedCallBack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationTileGeneratedCallBack.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlMeshFederationTileGeneratedCallBack.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 11
# Abstract		: Pathengine MeshFederationTileGenerated callback class
#
# Desc:
#
# 현재의 콜백 클래스는 PathEngine의 Mesh Federation 기능을 사용 할때 만들어지는
# 각 TILE 들의 파일들을 생성할 때 하는 행동들을 정의해주는 Callback class 이다.

# #ifndef _NTL_MESH_FEDERATION_TILE_GENERATED_CALLBACK_H_  (preprocessor? i barely know her)
_NTL_MESH_FEDERATION_TILE_GENERATED_CALLBACK_H_ = True

from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)
from NtlPathEngineDef import *  # noqa: F403 (it is fine)

class CNtlMeshFederationTileGeneratedCallBack(iMeshFederationTileGeneratedCallBack):
    # public:  (we are all consenting adults here)
    vecdef_AgentSize = list

    # public:  (we are all consenting adults here)
    def __init__(self, pTilingName, bPreProcessCollision=False, bPreProcessPathFind=False, vecAgentSize=None): ...

    # tile이 generated 될 때 사용되는 함수
    def tileGenerated(self, tileIndex, tileMesh) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_acTilingName = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]

    self.m_vecAgentSize: "vecdef_AgentSize" = None

    # Opt
    self.m_bPreProcessCollision: "bool" = None
    self.m_bPreProcessPathFind: "bool" = None


# #endif
