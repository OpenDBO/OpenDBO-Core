# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/rpteam.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/rpteam.c` (355 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

from rpteam import *  # noqa: F403 (it is fine)

from team import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpTeamStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

TeamModule = [ 0, 0 ]

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================
TeamEngineData = struct TeamEngineData
@dataclass  # was a struct
class TeamEngineData:
    self.teams: "RwLinkList" = None
    self.numOfTeams: "RwUInt32" = None
    self.allOptimized: "RwBool" = None

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
TeamEngineDataOffset = 0

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================
# --- Engine data ---
TEAMENGINEGETDATA = lambda engineInstance: None
(((engineInstance) + TeamEngineDataOffset))

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================
void
_rpTeamAddTeamToList( RpTeam *team )
    engineData: "TeamEngineData" = None

    RWFUNCTION(RWSTRING("_rpTeamAddTeamToList"))
    RWASSERT(None != team)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    engineData = TEAMENGINEGETDATA(RwEngineInstance)
    RWASSERT(None != engineData)

    engineData.numOfTeams += 1
    engineData.allOptimized = False

    rwLinkListAddLLLink(&(engineData.teams), &(team.list))

    RWRETURNVOID()

void
_rpTeamRemoveTeamFromList( RpTeam *team )
    engineData: "TeamEngineData" = None

    RWFUNCTION(RWSTRING("_rpTeamRemoveTeamFromList"))
    RWASSERT(None != team)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    engineData = TEAMENGINEGETDATA(RwEngineInstance)
    RWASSERT(None != engineData)

    RWASSERT(0 < engineData.numOfTeams)
    engineData.numOfTeams -= 1
    engineData.allOptimized = False

    rwLinkListRemoveLLLink(&(team.list))

    RWRETURNVOID()

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================
static void *
def TeamOpen(__RWUNUSEDRELEASE__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("TeamOpen"))
    RWASSERT(None != instance)

    # Create the team pipeline, only once
    if TeamModule.numInstances == 0:
        engineData: "TeamEngineData" = None
        ret: "RwBool" = None

        engineData = TEAMENGINEGETDATA(RwEngineInstance)

        engineData.numOfTeams = 0
        engineData.allOptimized = False

        # Create custom skin pipelines.
        ret = _rpTeamSkinCustomPipelineCreate()
        RWASSERT(ret)

        # Create custom static pipelines.
        ret = _rpTeamStaticCustomPipelineCreate()
        RWASSERT(ret)

        # Create custom shadow pipelines.
        ret = _rpTeamShadowPipelineCreate()
        RWASSERT(ret)

        # Create custom matfx pipeline.
        ret = _rpTeamMatFXPipelineCreate()
        RWASSERT(ret)

        rwLinkListInitialize(&(engineData.teams))

    # one more module instance
    TeamModule.numInstances += 1

    RWRETURN(instance)

static void *
def TeamClose(__RWUNUSEDRELEASE__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("TeamClose"))
    RWASSERT(None != instance)

    # one less module instance
    TeamModule.numInstances -= 1

    if TeamModule.numInstances == 0:
        engineData: "TeamEngineData" = None

        engineData = TEAMENGINEGETDATA(RwEngineInstance)
        RWASSERT(None != engineData)

        # Destroy custom skin pipelines.
        _rpTeamSkinCustomPipelineDestroy()

        # Destroy custom static pipelines.
        _rpTeamStaticCustomPipelineDestroy()

        # Destroy custom shadow pipelines.
        _rpTeamShadowPipelineDestroy()

        # Destroy custom matfx pipelines.
        _rpTeamMatFXPipelineDestroy()

        RWASSERT(0 == engineData.numOfTeams)

    RWRETURN(instance)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================


#
# \ingroup rpteam
# \ref RpTeamPluginAttach is called by the application to indicate that the
# team plugin should be attached. The call to this function should be placed
# between \ref RwEngineInit and \ref RwEngineOpen. The team plugin uses
# functionality from the following plugins, whilst must also be attached:
# \ref scenemanagement, \ref rphanim, \ref rpmatfx and \ref rpskin.
#
# \return True on success, false otherwise.
#
# \see RpTeamCreate
# \see RpTeamGetDictionary
# \see RpTeamGetPlayer
# \see RpTeamRender
# \see RpTeamLock
# \see RpTeamUnlock
# \see RpWorldPluginAttach
# \see RpSkinPluginAttach
# \see RpMatFXPluginAttach
RwBool
def RpTeamPluginAttach():
    success: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpTeamPluginAttach"))

    # Register engine plugIn
    TeamEngineDataOffset =
    RwEngineRegisterPlugin( len(TeamEngineData), rwID_TEAMPLUGIN, TeamOpen, TeamClose )
    if TeamEngineDataOffset < 0:
        RWRETURN(False)

    # Register material plugIn
    TeamMaterialDataOffset =
    RpMaterialRegisterPlugin( len(TeamMaterialData), rwID_TEAMPLUGIN, _rpTeamMaterialConstructor, _rpTeamMaterialDestructor, _rpTeamMaterialCopy )

    if TeamMaterialDataOffset < 0:
        RWRETURN(False)

    # At the moment we use rwID_TEAMPLUGIN, but lets not forget about
    # rwID_TEAMDICTIONARYPLUGIN which is actually used for the
    # dictionary chunks.
    # Register an atomic extension with zero size, this allows us
    # to register a rights callback.
    success = RpAtomicRegisterPlugin( 0, rwID_TEAMPLUGIN, None, None, None )
    RWASSERT(0 < success)

    # Attach a rights callback streaming function.
    success = RpAtomicSetStreamRightsCallBack( rwID_TEAMPLUGIN, _rpTeamDictionaryAtomicRights )
    RWASSERT(0 < success)

    # Hurrah
    RWRETURN(True)

#
# \ingroup rpteam
# \page rpteamoverview RpTeam Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpmatfx.h, rphanim.h, rpskin.h, rpteam.h
# \li \b Libraries: rwcore, rpworld, rpmatfx, rphanim, rpskin, rtquat, rpteam
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpMatFXPluginAttach,
# \ref RpHAnimPluginAttach, \ref RpSkinPluginAttach, \ref RpTeamPluginAttach
#
# \subsection overview Overview
# RpTeam is provided to develop teams of players which are similar in
# construction. The plugin is designed to optimize the rendering of a
# team of players.
#
# Before any of the plugin functions can be used, \ref RpTeamPluginAttach
# must be called to attach the plugin. The team plugin also uses
# functionality from the following plugins which must also be attached:
# RpWorld, RpHAnim, RpMatFX and RpSkin.
#
# The RpTeam plugin contains:
# \li Teams - collection of players
# \li Players - constructed from dictionary elements
# \li Dictionaries - contain an array of dictionary elements
# \li Shadows - can be attached to individual players or teams
# \li Levels of Detail (LOD) - defined per dictionary element
#
# \par Creating a Team
# -# \ref RpTeamPluginAttach attaches the team plugin.
# -# \ref RpTeamCreate creates a team consisting of players and player
# elements. The team is locked by default.
# -# \ref RpTeamDictionaryCreate creates a team dictionary.
# -# \ref RpTeamSetDictionary attaches the team dictionary to the team.
# -# \ref RpTeamDictionarySetLODElement adds LOD atomics to dictionary elements.
# -# \ref RpTeamPlayerSetElement assigns dictionary elements to players.
# -# \ref RpTeamSetShadows sets the shadows for the team.
# -# \ref RpTeamUnlock unlocks the team.
# -# \ref RpTeamRender renders the team.
#
# \par Dictionaries
#
# An RpTeamDictionary contains an array of dictionary elements to construct
# the team's players. Dictionary elements are set by calling
# \ref RpTeamDictionarySetLODElement.
#
# \par Players
#
# Each player is generated and rendered by selecting elements from the
# dictionary. Each player contains an array of indices which reference
# dictionary elements.
# \li \ref RpTeamPlayer represents a player in a team
# \li \ref RpTeamPlayerSetElement references a dictionary element to the player
# \li \ref RpTeamPlayerSetHierarchyFrame attaches a hierarchical frame to a
# player which is used to define skinning and rigid element positions
# \li \ref RpTeamMaterialSetTeamTexture sets a team specific base texture
# \li \ref RpTeamMaterialSetPlayerTexture overloads the material's base texture
# with a player specific texture
# \li \ref RpTeamMaterialSetPlayerDualTexture overloads the material's dual pass
# texture with a player specific texture
# \li \ref RpTeamPlayerGetBoundingSphere is used to get the player's bounding
# sphere.
# \li \ref RpTeamPlayerSetActivity is used to determine if the player should be
# considered for rendering.
# \li \ref RpTeamPlayerSetRenderCallBack is used to setup a player's render
# callback and to overload player specific data.
#
# \par Shadows
#
# Shadows can be assigned per player and per team.
# \li RpTeamShadows data structure contains the data for rendering a
# team's player shadow.
# \li \ref RpTeamSetShadows sets the shadow data for a team.
# \li \ref RpTeamPlayerSetShadows sets shadow data for an individual player
#
# \par Level of Detail
#
# Each player has a current LOD.
# \li \ref RpTeamPlayerSetSyncLODPerFrame calculates a player's LOD per frame.
# \li \ref RpTeamPlayerSetCurrentLOD sets a player's current LOD.
#
# \par Other Documents
# For more information about the RpTeam plugin refer to the \e Team
# \e Chapter in the User Guide.
#
