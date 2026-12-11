# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teammaterial.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teammaterial.c` (968 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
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
from rpmatfx import *  # noqa: F403 (it is fine)

from teammaterial import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from ....rpmatfx..effectPipes import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
TeamMaterialDataOffset = 0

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
static TEAMINLINE TeamMaterialTeamExt *
def TeamMaterialGetTeamIndex(materialData, team):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TeamMaterialGetTeamIndex"))
    RWASSERT(None != materialData)
    RWASSERT(None != team)

    for i in range(0, materialData.numOfTeams):
        if materialData.teams[i].team == team:
            RWRETURN(&(materialData.teams[i]))

    RWRETURN(None)

static TeamMaterialTeamExt *
def TeamMaterialSetupMaterial(material, team):
    materialTeamExt: "TeamMaterialTeamExt" = None
    materialData: "TeamMaterialData" = None

    RWFUNCTION(RWSTRING("TeamMaterialSetupMaterial"))
    RWASSERT(None != material)
    RWASSERT(None != team)

    materialData = TEAMMATERIALGETDATA(material)
    RWASSERT(None != materialData)

    if None != materialData.teams:
        # Try and find our team.
        materialTeamExt = TeamMaterialGetTeamIndex(materialData, team)

        if None != materialTeamExt:
            # Found it. So return.
            RWRETURN(materialTeamExt)
        else:
            # Doh need to realloc.
            teams: "TeamMaterialTeamExt" = None
            size: "RwUInt32" = None
            i: "RwUInt32" = None

            size = len(TeamMaterialTeamExt) *
            (materialData.numOfTeams + 1)
            teams = RwMalloc(size, rwID_TEAMPLUGIN | rwMEMHINTDUR_EVENT)

            if None == teams:
                RWERROR((E_RW_NOMEM, size))
                RWRETURN(None)
            memset(teams, 0, size)

            for i in range(0, materialData.numOfTeams):
                src = &(materialData.teams[i])

                teams[i].team = src.team
                teams[i].numOfPlayerSpecifics = src.numOfPlayerSpecifics
                teams[i].playerTextures = src.playerTextures
                teams[i].playerColors = src.playerColors

            # Free the old data.
            RwFree(materialData.teams)
            materialData.teams = teams

            # Mark the teamPlayerTeaxture to setup.
            materialTeamExt = &(materialData.teams[materialData.numOfTeams])
    else:
        # So no teams so set one up.
        size: "RwUInt32" = None

        size = len(TeamMaterialTeamExt) *
        (materialData.numOfTeams + 1)
        materialData.teams = RwMalloc(size, rwID_TEAMPLUGIN | rwMEMHINTDUR_EVENT)

        if None == materialData.teams:
            RWERROR((E_RW_NOMEM, size))
            RWRETURN(None)
        memset(materialData.teams, 0, size)

        # Mark the teamPlayerTexture to setup.
        materialTeamExt = &(materialData.teams[0])

        numOfPlayerSpecifics: "RwUInt32" = None
        effect: "RpMatFXMaterialFlags" = None
        textures: "RwTexture" = None
        colors: "RwRGBA" = None
        size: "RwUInt32" = None
        iColor: "RwUInt32" = None

        # Ok time to setup the teamPlayerTexture.
        RWASSERT(None != materialTeamExt)

        numOfPlayerSpecifics = team.data.numOfPlayers
        effect = RpMatFXMaterialGetEffects(material)
        # Reserve size for the material colors.
        size = len(RwRGBA) * numOfPlayerSpecifics
        # Might need more size for two sets of textures.
        if effect == rpMATFXEFFECTDUAL:
            numOfPlayerSpecifics *= 2
        # Reserve more space for the textures.
        size += len(RwTexture *) * numOfPlayerSpecifics

        # Malloc some space.
        textures = RwMalloc(size, rwID_TEAMPLUGIN | rwMEMHINTDUR_EVENT)

        # Did we get some?
        if None == textures:
            RWERROR((E_RW_NOMEM, size))
            RWRETURN(None)

        # Fix up the colors pointer.
        colors = (RwRGBA *)&(textures[numOfPlayerSpecifics])

        # Blank the memory.
        memset(textures, 0, size)

        # Initalise the colors to white.
        for iColor in range(0, team.data.numOfPlayers):
            colors[iColor].red = 255
            colors[iColor].green = 255
            colors[iColor].blue = 255
            colors[iColor].alpha = 255

        materialTeamExt.playerTextures = textures
        materialTeamExt.playerColors = colors
        materialTeamExt.numOfPlayerSpecifics = numOfPlayerSpecifics
        materialTeamExt.team = team

        materialData.numOfTeams += 1

    RWRETURN(materialTeamExt)

static TeamMaterialTeamExt *
def TeamMaterialSetPlayerTexture(materialTeamExt, index, texture):
    RWFUNCTION(RWSTRING("TeamMaterialSetPlayerTexture"))
    RWASSERT(None != materialTeamExt)
    RWASSERT(materialTeamExt.numOfPlayerSpecifics > index)

    if None != materialTeamExt.playerTextures[index]:
        RwTextureDestroy(materialTeamExt.playerTextures[index])
        materialTeamExt.playerTextures[index] = None

    if None != texture:
        materialTeamExt.playerTextures[index] = texture
        RwTextureAddRef(materialTeamExt.playerTextures[index])

    RWASSERT(materialTeamExt.playerTextures[index] == texture)
    RWRETURN(materialTeamExt)

static TEAMINLINE RwTexture *
def TeamMaterialGetPlayerTexture(materialTeamExt, index):
    RWFUNCTION(RWSTRING("TeamMaterialGetPlayerTexture"))
    RWASSERT(None != materialTeamExt)
    RWASSERT(materialTeamExt.numOfPlayerSpecifics > index)

    RWRETURN(materialTeamExt.playerTextures[index])

static TeamMaterialTeamExt *
def TeamMaterialSetPlayerColor(materialTeamExt, index, color):
    white = [255,255,255,255]

    RWFUNCTION(RWSTRING("TeamMaterialSetPlayerColor"))
    RWASSERT(None != materialTeamExt)
    RWASSERT(materialTeamExt.numOfPlayerSpecifics > index)

    # If no color is specified set to white.
    if None == color:
        color = white

    materialTeamExt.playerColors[index] = *color

    RWRETURN(materialTeamExt)

static TEAMINLINE RwRGBA *
def TeamMaterialGetPlayerColor(materialTeamExt, index):
    RWFUNCTION(RWSTRING("TeamMaterialGetPlayerColor"))
    RWASSERT(None != materialTeamExt)
    RWASSERT(materialTeamExt.numOfPlayerSpecifics > index)

    RWRETURN(&(materialTeamExt.playerColors[index]))

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================
void *
_rpTeamMaterialConstructor( void *object, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    materialData: "TeamMaterialData" = None

    RWFUNCTION(RWSTRING("_rpTeamMaterialConstructor"))
    RWASSERT(None != object)

    materialData = TEAMMATERIALGETDATA(object)
    RWASSERT(None != materialData)

    materialData.teams = None
    materialData.numOfTeams = 0

    RWRETURN(object)

void *
_rpTeamMaterialDestructor( void *object, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    materialData: "TeamMaterialData" = None

    RWFUNCTION(RWSTRING("_rpTeamMaterialDestructor"))
    RWASSERT(None != object)

    materialData = TEAMMATERIALGETDATA(object)
    RWASSERT(None != materialData)

    if 0 < materialData.numOfTeams:
        RwUInt32 i, j

        for i in range(0, materialData.numOfTeams):
            materialTeamExt: "TeamMaterialTeamExt" = None

            materialTeamExt = &(materialData.teams[i])
            RWASSERT(None != materialTeamExt)

            for j in range(0, materialTeamExt.numOfPlayerSpecifics):
                TeamMaterialSetPlayerTexture( materialTeamExt, j, None )

            # This frees the playerColors as well.
            # As the memory was malloced as one.
            RwFree(materialTeamExt.playerTextures)

            materialTeamExt.team = None
            materialTeamExt.numOfPlayerSpecifics = 0
            materialTeamExt.playerTextures = None

        RwFree(materialData.teams)

        materialData.teams = None
        materialData.numOfTeams = 0

    RWRETURN(object)

void *
_rpTeamMaterialCopy( void *dstObject, const void *srcObject, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    srcMaterial: "RpMaterial" = None
    srcMaterialData: "TeamMaterialData" = None

    dstMaterial: "RpMaterial" = None
    dstMaterialData: "TeamMaterialData" = None

    RWFUNCTION(RWSTRING("_rpTeamMaterialCopy"))
    RWASSERT(None != dstObject)
    RWASSERT(None != srcObject)

    srcMaterial = srcObject
    dstMaterial = dstObject

    srcMaterialData = (const TeamMaterialData *)
    TEAMMATERIALGETCONSTDATA(srcMaterial)
    RWASSERT(None != srcMaterialData)

    dstMaterialData = TEAMMATERIALGETDATA(dstMaterial)
    RWASSERT(None != dstMaterialData)

    # Does the source have any extension?
    if None != srcMaterialData.teams:
        RwUInt32 iTeams, iTextures
        effect: "RpMatFXMaterialFlags" = None

        effect = RpMatFXMaterialGetEffects(srcMaterial)

        for iTeams in range(0, srcMaterialData.numOfTeams):
            materialTeamExt: "TeamMaterialTeamExt" = None
            firstPass: "RwUInt32" = None
            iColor: "RwUInt32" = None

            materialTeamExt = &(srcMaterialData.teams[iTeams])
            firstPass = materialTeamExt.numOfPlayerSpecifics

            if effect == rpMATFXEFFECTDUAL:
                firstPass >>= 1

            for iTextures in range(0, firstPass):
                texture: "RwTexture" = None
                player: "RpTeamPlayer" = None
                playerIndex: "RwUInt32" = None

                playerIndex = iTextures
                texture = materialTeamExt.playerTextures[iTextures]
                player = RpTeamGetPlayer(materialTeamExt.team, playerIndex)

                RpTeamMaterialSetPlayerTexture( dstMaterial, player, texture )

                RWASSERT(srcMaterialData.teams[iTeams].playerTextures[iTextures] == dstMaterialData.teams[iTeams].playerTextures[iTextures])

            for iTextures in range(firstPass, materialTeamExt.numOfPlayerSpecifics):
                texture: "RwTexture" = None
                player: "RpTeamPlayer" = None
                playerIndex: "RwUInt32" = None

                playerIndex = ( materialTeamExt.numOfPlayerSpecifics - firstPass ) - 1
                texture = materialTeamExt.playerTextures[iTextures]
                player = RpTeamGetPlayer(materialTeamExt.team, playerIndex)

                RpTeamMaterialSetPlayerDualTexture( dstMaterial, player, texture )

                RWASSERT(srcMaterialData.teams[iTeams].playerTextures[iTextures] == dstMaterialData.teams[iTeams].playerTextures[iTextures])

            # We also copy the material colors.
            for iColor in range(0, firstPass):
                color: "RwRGBA" = None
                player: "RpTeamPlayer" = None
                playerIndex: "RwUInt32" = None

                playerIndex = iColor
                color = &(materialTeamExt.playerColors[iColor])
                player = RpTeamGetPlayer(materialTeamExt.team, playerIndex)

                RpTeamMaterialSetPlayerColor(dstMaterial, player, color)

                # #if (defined(RWDEBUG))  (preprocessor? i barely know her)
                if True:  # scoped block (python does not have those, so here is an if)
                    src = &(srcMaterialData.teams[iTeams].playerColors[iColor])
                    dst = &(dstMaterialData.teams[iTeams].playerColors[iColor])

                    RWASSERT( (src.red == dst.red) and (src.green == dst.green) and (src.blue == dst.blue) and (src.alpha == dst.alpha) )
                # #endif /* (defined(RWDEBUG)) */

            RWASSERT(srcMaterialData.teams[iTeams].team == dstMaterialData.teams[iTeams].team)
            RWASSERT(srcMaterialData.teams[iTeams].numOfPlayerSpecifics == dstMaterialData.teams[iTeams].numOfPlayerSpecifics)

    RWASSERT(srcMaterialData.numOfTeams == dstMaterialData.numOfTeams)
    RWRETURN(dstObject)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpteam
# \ref RpTeamMaterialSetTeamTexture is used to set a team specific base
# texture. This allows the developer to use a single piece of geometry and
# overload the texture that is used to render the texture with on a team
# basis. Hence it is possible to have a number of team's using the same
# pieces of geometry.
#
# If no texture is specified for a team or an individual player then the
# base texture is used when rendering. A player specific texture is used
# in favor of a team specific texture.
#
# A team specific texture can be removed by setting NULL for that team.
#
# \param material Pointer to the material.
# \param team     Pointer to the team.
# \param texture  Pointer to the texture.
#
# \return Returns a pointer to the material if successful or NULL if there
# is an error.
#
# \see RpTeamMaterialGetTeamTexture
# \see RpTeamMaterialSetPlayerTexture
# \see RpTeamMaterialGetPlayerTexture
# \see RpTeamMaterialSetPlayerDualTexture
# \see RpTeamMaterialGetPlayerDualTexture
RpMaterial *
def RpTeamMaterialSetTeamTexture(material, team, texture):
    materialData: "TeamMaterialData" = None
    materialTeamExt: "TeamMaterialTeamExt" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialSetTeamTexture"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != team)

    materialData = TEAMMATERIALGETDATA(material)
    RWASSERT(None != materialData)

    materialTeamExt = TeamMaterialSetupMaterial(material, team)
    if None != materialTeamExt:
        materialTeamExt.teamTexture = texture

    RWRETURN(None)

#
# \ingroup rpteam
# \ref RpTeamMaterialGetTeamTexture is used to return the defined team
# specific texture.
#
# \param material Pointer to the material.
# \param team     Pointer to the team.
#
# \return Returns a pointer to the texture if successful or NULL if there
# is an error.
#
# \see RpTeamMaterialSetTeamTexture
# \see RpTeamMaterialSetPlayerTexture
# \see RpTeamMaterialGetPlayerTexture
# \see RpTeamMaterialSetPlayerDualTexture
# \see RpTeamMaterialGetPlayerDualTexture
RwTexture *
def RpTeamMaterialGetTeamTexture(material, team):
    materialData: "TeamMaterialData" = None
    texture: "RwTexture" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialGetTeamTexture"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != team)

    materialData = TEAMMATERIALGETCONSTDATA(material)
    RWASSERT(None != materialData)

    texture = None

    if 0 < materialData.numOfTeams:
        materialTeamExt: "TeamMaterialTeamExt" = None

        materialTeamExt = TeamMaterialGetTeamIndex(materialData, team)
        if None != materialTeamExt:
            texture = materialTeamExt.teamTexture

    if None == texture:
        texture = RpMaterialGetTexture(material)

    RWRETURN(texture)

#
# \ingroup rpteam
# \ref RpTeamMaterialSetPlayerTexture is used to set a player specific base
# texture. This allows the developer to use a single piece of geometry and
# overload the texture that is used to render the texture with.
#
# If no texture is specified for an individual player then the team specific
# texture is used when rendering. If no player and team specific textures
# are defined then the base texture is used when rendering. A player
# specific texture can be removed by setting NULL for the player.
#
# \param material Pointer to the material.
# \param player   Pointer to the player.
# \param texture  Pointer to the texture.
#
# \return Returns a pointer to the material if successful or NULL if there
# is an error.
#
# \see RpTeamGetPlayer
# \see RpTeamMaterialGetPlayerTexture
# \see RpTeamMaterialSetPlayerDualTexture
# \see RpTeamMaterialGetPlayerDualTexture
RpMaterial *
def RpTeamMaterialSetPlayerTexture(material, player, texture):
    materialTeamExt: "TeamMaterialTeamExt" = None
    materialData: "TeamMaterialData" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialSetPlayerTexture"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != player)

    materialData = TEAMMATERIALGETDATA(material)
    RWASSERT(None != materialData)

    materialTeamExt = TeamMaterialSetupMaterial(material, player.team)
    if None != materialTeamExt:
        team: "RpTeam" = None
        playerIndex: "RwUInt32" = None

        team = player.team
        RWASSERT(None != team)

        playerIndex = player - team.players
        RWASSERT(team.data.numOfPlayers > playerIndex)

        TeamMaterialSetPlayerTexture(materialTeamExt, playerIndex, texture)

        RWRETURN(material)

    RWRETURN(None)

#
# \ingroup rpteam
# \ref RpTeamMaterialGetPlayerTexture is used to return the defined player
# specific texture.
#
# \param material Pointer to the material.
# \param player   Pointer to the player.
#
# \return Returns a pointer to the texture if successful or NULL if there
# is an error.
#
# \see RpTeamGetPlayer
# \see RpTeamMaterialSetPlayerTexture
# \see RpTeamMaterialSetPlayerDualTexture
# \see RpTeamMaterialGetPlayerDualTexture
RwTexture *
def RpTeamMaterialGetPlayerTexture(material, player):
    materialData: "TeamMaterialData" = None
    texture: "RwTexture" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialGetPlayerTexture"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != player)
    RWASSERT(None != player.team)

    materialData = TEAMMATERIALGETCONSTDATA(material)
    RWASSERT(None != materialData)

    texture = None

    if 0 < materialData.numOfTeams:
        materialTeamExt: "TeamMaterialTeamExt" = None
        team: "RpTeam" = None
        playerIndex: "RwUInt32" = None

        team = player.team
        RWASSERT(None != team)

        playerIndex = player - team.players
        RWASSERT(team.data.numOfPlayers > playerIndex)

        materialTeamExt = TeamMaterialGetTeamIndex(materialData, team)
        if None != materialTeamExt:
            texture = TeamMaterialGetPlayerTexture( materialTeamExt, playerIndex )
            if None == texture:
                texture = materialTeamExt.teamTexture

    if None == texture:
        texture = RpMaterialGetTexture(material)

    RWRETURN(texture)

#
# \ingroup rpteam
# \ref RpTeamMaterialSetPlayerDualTexture is used to set a player specific
# second pass texture. This allows the developer to use a single piece of
# geometry and overload the second pass texture that is used to render
# geometry.
#
# If no texture is specified for an individual player then the generic
# material effect second pass texture is used when rendering. A player
# specific second pass texture can be removed by setting NULL for the player.
#
# \param material Pointer to the material.
# \param player   Pointer to the player.
# \param texture  Pointer to the texture.
#
# \return Returns a pointer to the material if successful or NULL if there
# is an error.
#
# \see RpTeamGetPlayer
# \see RpTeamMaterialSetPlayerTexture
# \see RpTeamMaterialGetPlayerTexture
# \see RpTeamMaterialGetPlayerDualTexture
RpMaterial *
def RpTeamMaterialSetPlayerDualTexture(material, player, texture):
    materialTeamExt: "TeamMaterialTeamExt" = None
    materialData: "TeamMaterialData" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialSetPlayerDualTexture"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != player)

    materialData = TEAMMATERIALGETDATA(material)
    RWASSERT(None != materialData)

    materialTeamExt = TeamMaterialSetupMaterial(material, player.team)
    if None != materialTeamExt:
        team: "RpTeam" = None
        playerIndex: "RwUInt32" = None
        dualIndex: "RwUInt32" = None

        team = player.team
        RWASSERT(None != team)

        playerIndex = player - team.players
        RWASSERT(team.data.numOfPlayers > playerIndex)

        dualIndex = materialTeamExt.numOfPlayerSpecifics - (playerIndex + 1)
        TeamMaterialSetPlayerTexture(materialTeamExt, dualIndex, texture)

        RWRETURN(material)

    RWRETURN(None)

#
# \ingroup rpteam
# \ref RpTeamMaterialGetPlayerDualTexture is used to return the defined
# second pass player specific texture.
#
# \param material Pointer to the material.
# \param player   Pointer to the player.
#
# \return Returns a pointer to the texture if successful or NULL if there
# is an error.
#
# \see RpTeamGetPlayer
# \see RpTeamMaterialSetPlayerTexture
# \see RpTeamMaterialGetPlayerTexture
# \see RpTeamMaterialSetPlayerDualTexture
RwTexture *
def RpTeamMaterialGetPlayerDualTexture(material, player):
    materialData: "TeamMaterialData" = None
    texture: "RwTexture" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialGetPlayerDualTexture"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != player)

    materialData = TEAMMATERIALGETCONSTDATA(material)
    RWASSERT(None != materialData)

    texture = None

    if 0 < materialData.numOfTeams:
        materialTeamExt: "TeamMaterialTeamExt" = None
        team: "RpTeam" = None
        playerIndex: "RwUInt32" = None
        dualIndex: "RwUInt32" = None

        team = player.team
        RWASSERT(None != team)

        playerIndex = player - team.players
        RWASSERT(team.data.numOfPlayers > playerIndex)

        materialTeamExt = TeamMaterialGetTeamIndex(materialData, team)
        if None != materialTeamExt:
            dualIndex = materialTeamExt.numOfPlayerSpecifics
            - (playerIndex + 1)
            texture = TeamMaterialGetPlayerTexture(materialTeamExt, dualIndex)

    if None == texture:
        materialData: "rpMatFXMaterialData" = None
        dualData: "MatFXDualData" = None

        materialData = *MATFXMATERIALGETCONSTDATA(material)
        RWASSERT(None != materialData)

        dualData = &(materialData.data[rpSECONDPASS].data.dual)
        RWASSERT(None != dualData)

        texture = dualData.texture

    RWRETURN(texture)

# ---------------------------------------------------------------------------

#
# \ingroup rpteam
# \ref RpTeamMaterialSetPlayerColor is used to set a player specific
# material color. This allows the developer to use a single piece of
# geometry and overload the material color that is used to render the
# geometry.
#
# If no player specific material color is specified for an individual
# player then the color is assumed to be white. If no material color is
# specificed for any player then the generic material color is used when
# rendering.
#
# \param material Pointer to the material.
# \param player   Pointer to the player.
# \param color    Pointer to the base pass material color.
#
# \return Returns a pointer to the material if successful or NULL if
# there is an error.
#
# \see RpTeamGetPlayer
# \see RpTeamMaterialGetPlayerColor
# \see RpMaterialSetColor
# \see RpMaterialGetColor
RpMaterial *
def RpTeamMaterialSetPlayerColor(material, player, color):
    materialTeamExt: "TeamMaterialTeamExt" = None
    materialData: "TeamMaterialData" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialSetPlayerColor"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != player)

    materialData = TEAMMATERIALGETDATA(material)
    RWASSERT(None != materialData)

    materialTeamExt = TeamMaterialSetupMaterial(material, player.team)
    if None != materialTeamExt:
        team: "RpTeam" = None
        playerIndex: "RwUInt32" = None

        team = player.team
        RWASSERT(None != team)

        playerIndex = player - team.players
        RWASSERT(team.data.numOfPlayers > playerIndex)

        TeamMaterialSetPlayerColor(materialTeamExt, playerIndex, color)

        RWRETURN(material)

    RWRETURN(None)

#
# \ingroup rpteam
# \ref RpTeamMaterialGetPlayerColor is used to retrieve the player
# specific material color.
#
# If no player specific material color is specified for an individual
# player then the color is assumed to be white. If no material color is
# specificed for any player then the generic material color is used when
# rendering.
#
# \param material Pointer to the material.
# \param player   Pointer to the player.
#
# \return Returns a pointer to the color if successful or NULL if there
# is an error.
#
# \see RpTeamGetPlayer
# \see RpTeamMaterialGetPlayerColor
# \see RpMaterialSetColor
# \see RpMaterialGetColor
const RwRGBA *
def RpTeamMaterialGetPlayerColor(material, player):
    materialData: "TeamMaterialData" = None
    color: "RwRGBA" = None

    RWAPIFUNCTION(RWSTRING("RpTeamMaterialGetPlayerColor"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != material)
    RWASSERT(None != player)

    materialData = TEAMMATERIALGETCONSTDATA(material)
    RWASSERT(None != materialData)

    color = None

    if 0 < materialData.numOfTeams:
        materialTeamExt: "TeamMaterialTeamExt" = None
        team: "RpTeam" = None
        playerIndex: "RwUInt32" = None

        team = player.team
        RWASSERT(None != team)

        playerIndex = player - team.players
        RWASSERT(team.data.numOfPlayers > playerIndex)

        materialTeamExt = TeamMaterialGetTeamIndex(materialData, team)
        if None != materialTeamExt:
            color = TeamMaterialGetPlayerColor( materialTeamExt, playerIndex )

    if None == color:
        color = RpMaterialGetColor(material)

    RWRETURN(color)
