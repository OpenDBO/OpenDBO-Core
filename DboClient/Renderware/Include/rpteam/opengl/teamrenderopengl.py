# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamrenderopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamrenderopengl.c` (455 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamrenderopengl.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpteam import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from teamrenderopengl import *  # noqa: F403 (it is fine)
from teamskinopengl import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================
TeamOpenGLDirectionalLightFound = False
TeamOpenGLAmbientLightFound = False


# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================

void: "static" = None
_rpTeamOpenGLUpdateLights(const RpTeam *team)


# =====================================================================
# Global function definitions
# =====================================================================

void
_rwOpenGLTeamLightingCB(void * object __RWUNUSEDRELEASE__)
    RWFUNCTION("_rwOpenGLTeamLightingCB")

    RWASSERT(object)

    if TeamOpenGLAmbientLightFound or TeamOpenGLDirectionalLightFound:
        RwOpenGLEnable(rwGL_LIGHTING)

    RWRETURNVOID()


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
    _rpTeamOpenGLUpdateLights(team)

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

# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpTeamOpenGLUpdateLights
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
_rpTeamOpenGLUpdateLights(const RpTeam *team)
    RWFUNCTION(RWSTRING("_rpTeamOpenGLUpdateLights"))

    TeamOpenGLDirectionalLightFound = (None != team.lights[rpTEAMDIRECTIONAL1LIGHT])
    TeamOpenGLAmbientLightFound = (None != team.lights[rpTEAMAMBIENTLIGHT])

    # early out
    if (False == TeamOpenGLDirectionalLightFound) and (False == TeamOpenGLAmbientLightFound):
        RWRETURNVOID()

    _rwOpenGLLightsGlobalLightsEnable(rpLIGHTLIGHTATOMICS,False)

    if team.lights[rpTEAMDIRECTIONAL1LIGHT] != None:
        _rwOpenGLLightsAddDirectionalLight(team.lights[rpTEAMDIRECTIONAL1LIGHT])

    if team.lights[rpTEAMAMBIENTLIGHT] != None:
        _rwOpenGLLightsAddAmbientLight(team.lights[rpTEAMAMBIENTLIGHT])

    if TeamOpenGLDirectionalLightFound and TeamOpenGLAmbientLightFound:
        _rwOpenGLLightsEnable(True)

        RWRETURNVOID()

    # Find world lights
    if None != RWSRCGLOBAL(curWorld):
        world: "RpWorld" = None
        cur: "RwLLLink" = None
        end: "RwLLLink" = None

        world = RWSRCGLOBAL(curWorld)

        cur = rwLinkListGetFirstLLLink(world.directionalLightList)
        end = rwLinkListGetTerminator(world.directionalLightList)
        while cur != end:
            RpLight *const light =
            rwLLLinkGetData(cur, RpLight, inWorld)

            # NB light may actually be a dummyTie from a enclosing ForAll
            if light and (rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS)):
                if RpLightGetType(light) == rpLIGHTDIRECTIONAL:
                    if not TeamOpenGLDirectionalLightFound:
                        _rwOpenGLLightsAddDirectionalLight(light)

                        TeamOpenGLDirectionalLightFound = True
                elif RpLightGetType(light) == rpLIGHTAMBIENT:
                    if not TeamOpenGLAmbientLightFound:
                        _rwOpenGLLightsAddAmbientLight(light)

                        TeamOpenGLAmbientLightFound = True

                if TeamOpenGLDirectionalLightFound and TeamOpenGLAmbientLightFound:
                    _rwOpenGLLightsEnable(True)

                    RWRETURNVOID()

            # Next
            cur = rwLLLinkGetNext(cur)

    _rwOpenGLLightsEnable(False)

    RWRETURNVOID()
