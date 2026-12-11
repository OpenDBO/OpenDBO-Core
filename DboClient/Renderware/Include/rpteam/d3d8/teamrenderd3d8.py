# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamrenderd3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamrenderd3d8.c` (358 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from rpdbgerr import *  # noqa: F403 (it is fine)

from ........rpskin2..skin import *  # noqa: F403 (it is fine)

from teamrenderd3d8 import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from teamskind3d8 import *  # noqa: F403 (it is fine)

#
#
#
# D3D8 RENDER
#
#

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
const RpTeam *
_rpTeamRender(const RpTeam *team)
    RwUInt32 i, j

    RWFUNCTION(RWSTRING("_rpTeamRender"))
    RWASSERT(None != team)
    RWASSERT(None != team.dictionary.elements)
    RWASSERT(None != team.players)
    RWASSERT(rpNATEAMLOCKMODE == team.lockFlags)
    RWASSERT(team.opData.optimized)

    # Update lights
    _rpTeamD3D8UpdateLights(team)

    # Render skinned element, through the optimizations.
    RWASSERT(team.opData.skin.optimized)
    if None != team.opData.skin.data:
        skinOpData = &(team.opData.skin)

        for i in range(0, skinOpData.numElements):
            opData = &(skinOpData.data[i])

            RWASSERT(None != opData)
            RWASSERT(0 < opData.numClones)
            RWASSERT(None != opData.lodAtomic)
            RWASSERT(None != opData.skinRender)

            for j in range(0, opData.numClones):
                renderData: "RpTeamRenderSkin" = None
                player: "RpTeamPlayer" = None

                # Get the render data.
                renderData = &(opData.skinRender[j])
                RWASSERT(None != renderData)
                RWASSERT(None != renderData.player)
                RWASSERT(None != renderData.matrixCache)

                # Grab the player.
                player = renderData.player

                # Set the matrix cache.
                _rpTeamSkinSetCurrentMatrixCache(renderData.matrixCache)

                # #if (defined(TEAMSHADOWALLINONE))  (preprocessor? i barely know her)
                if player.flags & TEAMPLAYERRENDER:
                    # #else /* (defined(TEAMSHADOWALLINONE)) */
                    if player.shadowData.playerClip != 0:
                        pass  # TODO(snake): port the rest of this
                        # #endif /* (defined(TEAMSHADOWALLINONE)) */
                    if True:  # scoped block (python does not have those, so here is an if)
                        atomic: "RpAtomic" = None
                        lod: "RwUInt32" = None

                        # Get the lod.
                        lod = player.lod.currentLOD

                        # Grab the lod atomic.
                        atomic = (*(opData.lodAtomic))[lod]
                        TEAMCHECKLODATOMIC(atomic)

                        # Set the atomics frame.
                        _rpTeamAtomicSetFrame(atomic, player.frame)

                        # Render Away!
                        atomic = _rpTeamPlayerRenderAtomic(atomic, team, player)
                        RWASSERT(None != atomic)

                        _rpTeamAtomicSetFrame(atomic, None)

    # Render static element.
    RWASSERT(team.opData.stat.optimized)
    if None != team.opData.stat.data:
        staticOpData = &(team.opData.stat)

        for i in range(0, staticOpData.numElements):
            opData = &(staticOpData.data[i])

            RWASSERT(None != opData)
            RWASSERT(0 < opData.numClones)
            RWASSERT(None != opData.lodAtomic)
            RWASSERT(None != opData.staticRender)

            for j in range(0, opData.numClones):
                renderData: "RpTeamRenderStatic" = None
                player: "RpTeamPlayer" = None

                # Get the render data.
                renderData = &(opData.staticRender[j])
                RWASSERT(None != renderData)
                RWASSERT(None != renderData.matrices)
                RWASSERT(None != renderData.player)

                # Grab the player.
                player = renderData.player

                # Render the player?
                if player.shadowData.playerClip != 0:
                    atomic: "RpAtomic" = None
                    frame: "RwFrame" = None
                    matrix: "RwMatrix" = None
                    lod: "RwUInt32" = None

                    # Get the lod.
                    lod = player.lod.currentLOD

                    # Grab the lod atomic.
                    atomic = (*(opData.lodAtomic))[lod]
                    TEAMCHECKLODATOMIC(atomic)

                    # Grab the atomics frame.
                    frame = RpAtomicGetFrame(atomic)
                    RWASSERT(None != frame)

                    # Grab the frame matrix.
                    matrix = TeamFrameGetLTM(frame)
                    RWASSERT(None != matrix)

                    # Update it's matrix.
                    TeamMatrixCopy(matrix, renderData.matrices)

                    # Let the pipeline update the world bounding sphere.
                    rwObjectSetPrivateFlags( atomic, rwObjectGetPrivateFlags(atomic) | rpATOMICPRIVATEWORLDBOUNDDIRTY )

                    # Render Away!
                    atomic = _rpTeamPlayerRenderAtomic(atomic, team, player)
                    RWASSERT(None != atomic)

    if _rpTeamD3D8MaxBonesHardwareSupported > 0:
        # Render skinned shadow element, through the optimizations.
        RWASSERT(team.opData.skin.optimized)
        if None != team.opData.skin.data:
            skinOpData = &(team.opData.skin)
            lod: "RpTeamElementLOD" = None

            RWASSERT(None != team.shadows)
            lod = team.shadows.shadowLOD
            RWASSERT(rpTEAMELEMENTLODSUP > lod)

            for i in range(0, skinOpData.numElements):
                opData = &(skinOpData.data[i])
                atomic: "RpAtomic" = None

                RWASSERT(None != opData)
                RWASSERT(0 < opData.numClones)
                RWASSERT(None != opData.lodAtomic)
                RWASSERT(None != opData.skinRender)

                # Grab the shadow lod atomic.
                atomic = (*(opData.lodAtomic))[lod]
                TEAMCHECKLODATOMIC(atomic)

                for j in range(0, opData.numClones):
                    renderData: "RpTeamRenderSkin" = None
                    player: "RpTeamPlayer" = None

                    # Get the render data.
                    renderData = &(opData.skinRender[j])
                    RWASSERT(None != renderData)
                    RWASSERT(None != renderData.player)
                    RWASSERT(None != renderData.matrixCache)

                    # Grab the player.
                    player = renderData.player

                    if (player.flags & TEAMPLAYERSHADOW) and (player.shadowData.renderNumShadows > 0):
                        hierarchy: "RpHAnimHierarchy" = None
                        geometry: "RpGeometry" = None
                        skin: "RpSkin" = None

                        hierarchy = RpHAnimFrameGetHierarchy(player.frame)

                        geometry = RpAtomicGetGeometry(atomic)

                        skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

                        _rpTeamD3D8UsingVertexShader = (hierarchy != None and skin != None and skin.boneData.numUsedBones <= _rpTeamD3D8MaxBonesHardwareSupported)

                        if _rpTeamD3D8UsingVertexShader:
                            _rpTeamD3D8UsingLocalSpace = (hierarchy.numNodes > _rpTeamD3D8MaxBonesHardwareSupported)

                            # Set the matrix cache.
                            _rpTeamSkinSetCurrentMatrixCache(renderData.matrixCache)

                            # Set the atomics frame.
                            _rpTeamAtomicSetFrame(atomic, player.frame)

                            # Render Away!
                            atomic = _rpTeamShadowRenderAtomic(atomic, player)
                            RWASSERT(None != atomic)

                            _rpTeamAtomicSetFrame(atomic, None)

    # Render static shadow element.
    RWASSERT(team.opData.stat.optimized)
    if None != team.opData.stat.data:
        staticOpData = &(team.opData.stat)
        lod: "RpTeamElementLOD" = None

        RWASSERT(None != team.shadows)
        lod = team.shadows.shadowLOD
        RWASSERT(rpTEAMELEMENTLODSUP > lod)

        for i in range(0, staticOpData.numElements):
            opData = &(staticOpData.data[i])
            atomic: "RpAtomic" = None
            frame: "RwFrame" = None
            matrix: "RwMatrix" = None

            RWASSERT(None != opData)
            RWASSERT(0 < opData.numClones)
            RWASSERT(None != opData.lodAtomic)
            RWASSERT(None != opData.staticRender)

            # Grab the lod atomic.
            atomic = (*(opData.lodAtomic))[lod]
            TEAMCHECKLODATOMIC(atomic)

            # Grab the atomics frame.
            frame = RpAtomicGetFrame(atomic)
            RWASSERT(None != frame)

            # Grab the frame matrix.
            matrix = TeamFrameGetLTM(frame)
            RWASSERT(None != matrix)

            for j in range(0, opData.numClones):
                renderData: "RpTeamRenderStatic" = None
                player: "RpTeamPlayer" = None

                # Get the render data.
                renderData = &(opData.staticRender[j])
                RWASSERT(None != renderData)
                RWASSERT(None != renderData.matrices)
                RWASSERT(None != renderData.player)

                # Grab the player.
                player = renderData.player

                # Render the player?
                if (player.flags & TEAMPLAYERSHADOW) and (player.shadowData.renderNumShadows > 0):

                    # Update it's matrix.
                    TeamMatrixCopy(matrix, renderData.matrices)

                    # Let the pipeline update the world bounding sphere.
                    rwObjectSetPrivateFlags( atomic, rwObjectGetPrivateFlags(atomic) | rpATOMICPRIVATEWORLDBOUNDDIRTY )

                    # Render Away!
                    atomic = _rpTeamShadowRenderAtomic(atomic, player)
                    RWASSERT(None != atomic)

    # Close any globally open pipelines.
    _rpTeamPipeCloseGlobalPipe()

    RWRETURN(team)
