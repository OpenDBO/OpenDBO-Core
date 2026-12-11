# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/rpteam.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/rpteam.h` (628 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RPTEAM_H  (preprocessor? i barely know her)
RPTEAM_H = True

#
# \defgroup rpteam RpTeam
# \ingroup fxpack
#
# Team Plugin for RenderWare.

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpskin import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Defines ---------------------------------------------------------------*
# ===========================================================================

#
# \ingroup rpteam
# \ref rpTEAMELEMENTUNUSED should be used for the dictionary index when
# disabling an element that a player is constructed.
# A player is constructed using \ref RpTeamPlayerSetElement
rpTEAMELEMENTUNUSED = (~((RwUInt32)0))

#
# \ingroup rpteam
# \ref rpTEAMELEMENTMAXLOD defines the maximum number of level of details
# that can be added to the dictionary for a single element.
#
# \see RpTeamDictionarySetLODElement
# \see RpTeamDictionaryGetLODElement
# \see RpTeamPlayerSetCurrentLOD
# \see RpTeamPlayerGetCurrentLOD
rpTEAMELEMENTMAXLOD = (5)

#
# \ingroup rpteam
# \ref rpTEAMMAXNUMSHADOWS defines the maximum number of shadows the Team
# plugin can render.
#
# \see RpTeamShadows
# \see RpTeamSetShadows
# \see RpTeamGetShadows
rpTEAMMAXNUMSHADOWS = (4)

#
# \ingroup rpteam
# \ref rpTEAMMAXNUMBONES defines the maximum number of bones the Team
# plugin can render for a single skinned character.
rpTEAMMAXNUMBONES = (32)

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================

#
# \ingroup rpteam
# \ref RpTeamElementType defines the different type of atomic which the
# Team can control. The type is used when setting elements into the team's
# dictionary.
#
# \see RpTeamDictionarySetElement
# \see RpTeamDictionaryGetElement
class RpTeamElementType(IntEnum):
    rpNATEAMELEMENTTYPE = 0
    rpTEAMELEMENTSTATIC = 0x01
    /**<The atomic contains static geometry.  */ = auto()
    rpTEAMELEMENTSKINNED = 0x02
    /**<The atomic contains skinned geometry. */ = auto()
    rpTEAMELEMENTPATCH = 0x04
    /**<The atomic contains patched geometry. */ = auto()
    rpTEAMELEMENTALL = 0xff
    rpTEAMELEMENTFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpTeamElementType = enum RpTeamElementType

#
# \ingroup rpteam
# \ref RpTeamLockMode defines the different areas of the team which can be
# locked and then altered.
#
# \see RpTeamLock
# \see RpTeamUnlock
class RpTeamLockMode(IntEnum):
    rpNATEAMLOCKMODE = 0
    rpTEAMLOCKDICTIONARY = 0x01
    /**<Lock the team's dictionary.         */ = auto()
    rpTEAMLOCKPLAYERS = 0x02
    /**<Lock the team's players.            */ = auto()
    rpTEAMLOCKPLAYERLODS = 0x04
    /**<Lock the team's player's LODS.      */ = auto()
    rpTEAMLOCKTEAMLOD = 0x08
    /**<Lock the team LOD setup.            */ = auto()
    rpTEAMLOCKTEXDICTIONARYS = 0x10
    /**<Lock the team's texture dictionary. */ = auto()
    rpTEAMLOCKSHADOWS = 0x20
    /**<Lock the team shadow data.          */ = auto()
    rpTEAMLOCKPLAYERSHADOWS = 0x40
    /**<Lock the team's player shadows.     */ = auto()
    rpTEAMLOCKLIGHTS = 0x80
    /**<Lock the team's persistent lights.  */ = auto()
    rpTEAMLOCKALL = 0xff
    /**<Lock the entire team.               */ = auto()
    rpTEAMLOCKFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpTeamLockMode = enum RpTeamLockMode

#
# \ingroup rpteam
# \ref RpTeamElementLOD defines the special LOD elements. The values
# rpTEAMELEMENTLODSHADOW1 and rpTEAMELEMENTLODSHADOW4 are used whilst
# rendering the player shadows and should be heavily reduced LOD.
#
# \see RpTeamShadows
# \see RpTeamDictionarySetLODElement
# \see RpTeamDictionaryGetLODElement
class RpTeamElementLOD(IntEnum):
    rpTEAMELEMENTLODFIRST = 0
    /**<Highest LOD.     */ = auto()
    rpTEAMELEMENTLODMAX = rpTEAMELEMENTMAXLOD
    /**<Lowest LOD.      */ = auto()
    rpTEAMELEMENTLODSHADOW1 = rpTEAMELEMENTMAXLOD
    /**<One shadow LOD.  */ = auto()
    rpTEAMELEMENTLODSHADOW4 = auto()
    /**<Four shadow LOD. */ = auto()
    rpTEAMELEMENTLODSUP = auto()
    rpTEAMELEMENTLODFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpTeamElementLOD = enum RpTeamElementLOD

#
# \ingroup rpteam
# \ref RpTeamRenderMode defines the rendering features to enable. These
# flags can be ORed together to control the \ref RpTeamRender functions.
#
# \see RpTeamRender
class RpTeamRenderMode(IntEnum):
    rpNATEAMRENDERMODE = 0x00
    rpTEAMRENDERUPDATELODS = 0x01
    /**<Update player LOD.           */ = auto()
    rpTEAMRENDERUPDATEVISIBILITY = 0x02
    /**<Update player visibility.    */ = auto()
    rpTEAMRENDERUPDATEHIERARCHYS = 0x04
    /**<Update player hierarchys.    */ = auto()
    rpTEAMRENDERTEAM = 0x08
    /**<Render team players.         */ = auto()
    rpTEAMRENDERALL = 0x0F
    /**<Enable all render functions. */ = auto()
    rpTEAMRENDERFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpTeamRenderMode = enum RpTeamRenderMode

RpTeamShadows = struct RpTeamShadows
#
# \ingroup rpteam
# \struct RpTeamShadows
# contains the data for rendering a teams shadows.
# Each team has it's own shadow data.
#
# \see RpTeamSetShadows
# \see RpTeamGetShadows
@dataclass  # was a struct
class RpTeamShadows:
    self.shadowFrames = [None] * rpTEAMMAXNUMSHADOWS  # was RwFrame[rpTEAMMAXNUMSHADOWS]
    /**<Frames of projection. */
    self.shadowValues = [None] * rpTEAMMAXNUMSHADOWS  # was RwReal[rpTEAMMAXNUMSHADOWS]
    /**<Shadow darkness. */
    self.shadowPlane: "RwFrame" = None
    /**<Plane the shadows are projected onto. */
    self.number: "RwUInt32" = None
    /**<Number of shadows to render. */
    self.shadowLOD: "RpTeamElementLOD" = None
    /**<LOD to render. */

#
# \ingroup rpteam
# \ref RpTeamPlayer represents a player in a team. They are retrieved by
# \ref RpTeamGetPlayer. This should be considered an opaque type. Use the
# RpTeamPlayer API functions to access it.
#
# \see RpTeamPlayerSetElement
# \see RpTeamPlayerGetElement
# \see RpTeamPlayerSetHierarchyFrame
# \see RpTeamPlayerGetHierarchyFrame
# \see RpTeamPlayerSetActivity
# \see RpTeamPlayerGetActivity
# \see RpTeamPlayerSetRenderCallBack
# \see RpTeamPlayerGetRenderCallBack
# \see RpTeamPlayerSetCurrentLOD
# \see RpTeamPlayerGetCurrentLOD
# \see RpTeamPlayerSetSyncLODPerFrame
# \see RpTeamPlayerGetSyncLODPerFrame
# \see RpTeamPlayerGetBoundingSphere
RpTeamPlayer = struct RpTeamPlayer

#
# \ingroup rpteam
# \ref RpTeamDictionary represents the part dictionary of a team. It can be
# retrieved by \ref RpTeamGetDictionary. This should be considered an opaque
# type. Use the RpTeamDictionary API functions to access it.
#
# \see RpTeamDictionaryGetNumOfElements
# \see RpTeamDictionarySetElement
# \see RpTeamDictionaryGetElement
# \see RpTeamDictionarySetLODElement
# \see RpTeamDictionaryGetLODElement
RpTeamDictionary = struct RpTeamDictionary

#
# \ingroup rpteam
# \ref RpTeam represents a single team. This should be considered an opaque
# type. Use the RpTeam API functions to access it.
#
# \see RpTeamCreate
# \see RpTeamDestroy
# \see RpTeamGetNumberOfPlayers
# \see RpTeamGetNumberOfElements
# \see RpTeamGetDictionary
# \see RpTeamGetPlayer
# \see RpTeamRender
# \see RpTeamLock
# \see RpTeamUnlock
# \see RpTeamSetShadows
# \see RpTeamGetShadows
RpTeam = struct RpTeam

#
# \ingroup rpteam
# \ref RpTeamLODCamera represents a camera within the team used to
# calculate the LOD for the players.
#
# \see RpTeamSetLODCamera
# \see RpTeamGetLODCamera
RpTeamLODCamera = RwCamera

#
# \ingroup rpteam
# \ref RpTeamLODData represents the user data to be passed to the
# \ref RpTeamLODCallBack function.
#
# \see RpTeamSetLODCallBack
# \see RpTeamGetLODCallBack
RpTeamLODData = void

#
# \ingroup rpteam
# \ref RpTeamRenderData represents the user data to be passeds to the
# \ref RpTeamPlayerRenderCallBack function.
#
# \see RpTeamPlayerSetRenderCallBack
# \see RpTeamPlayerGetRenderCallBack
RpTeamRenderData = void

#
# \ingroup rpteam
# \ref RpTeamLODCallBack represents the function called from
# \ref RpTeamRender to calculate the correct LOD for each player. Only
# players which are active in the team will be processed,
# \ref RpTeamPlayerSetActivity. A player will also be processed if it
# has been set to synchronize per frame, \ref RpTeamPlayerSetSyncLODPerFrame.
#
# \param team         Team which is being rendered.
# \param playerIndex  Index of player to calculate LOD.
# \param data         User callback data.
#
# \return The present LOD of the player.
#
# \see RpTeamPlayerSetRenderCallBack
# \see RpTeamPlayerGetRenderCallBack
# \see RpTeamPlayerSetActivity
# \see RpTeamPlayerGetActivity
# \see RpTeamPlayerSetSyncLODPerFrame
# \see RpTeamPlayerGetSyncLODPerFrame
# typedef RwUInt32(*RpTeamLODCallBack) (const RpTeam * team, RwUInt32 playerIndex, RpTeamLODData data)

#
# \ingroup rpteam
# \ref RpTeamPlayerRenderCallBack represents the function called from
# \ref RpTeamRender to allow player specific alteration to atomics. The
# callback is set per player by \ref RpTeamPlayerSetRenderCallBack.
#
# \param team        Team which the player is a member of.
# \param playerIndex Index of player being rendered.
# \param atomic      Atomic which is being rendered as a part of the player.
# \param data        User callback data.
#
# \return Pointer to the current atomic.
# typedef RpAtomic *(*RpTeamPlayerRenderCallBack) (const RpTeam * team, RwUInt32 playerIndex, RpAtomic * atomic, RpTeamRenderData data)

#
# \ingroup rpteam
# \ref RpTeamCameraTestSphereData represents the user data to be
# passed to the \ref RpTeamCameraTestSphere function.
#
# \see RpTeamSetCameraTestSphereCallBack
# \see RpTeamGetCameraTestSphereCallBack
RpTeamCameraTestSphereData = void

#
# \ingroup rpteam
# \ref RpTeamCameraTestSphere represents the function called from
# \ref RpTeamRender to allow custom player culling. The callback is
# set per team by \ref RpTeamSetCameraTestSphereCallBack.
#
# The function should return:
# \li \ref rwSPHEREOUTSIDE  Don't render this player.
# \li \ref rwSPHEREBOUNDARY Render the player clipped.
# \li \ref rwSPHEREINSIDE   Render the player unclipped.
#
# Even if \ref rwSPHEREOUTSIDE is returned, \ref RpTeam may still
# decide to render the player's shadows if they're visible.
#
# To stop a player from being rendered completely unselect the
# player with \ref RpTeamPlayerSetActivity
#
# \param team        Team which the player is a member of.
# \param playerIndex Index of player being camera tested.
# \param camera      Camera to test the player against.
# \param sphere      World space transformed player bounding sphere.
# \param data        User callback data.
#
# \return A \ref RwFrustumTestResult value indicating the
# result. Results can be: outside the frustum (\ref rwSPHEREOUTSIDE), on
# the boundary of the frustum (\ref rwSPHEREBOUNDARY), or totally within
# the frustum (\ref rwSPHEREINSIDE). Returns (\ref rwSPHEREOUTSIDE)
# if an error occurred.
#
#
# \see RpTeamSetCameraTestSphereCallBack
# \see RpTeamGetCameraTestSphereCallBack
# typedef RwFrustumTestResult (* RpTeamCameraTestSphere)
(const RpTeam * team, RwUInt32 playerIndex, const RwCamera * camera, const RwSphere * sphere, RpTeamCameraTestSphereData data)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ---------------------------------------------------------------------------
    # -   Plugin functions                                                      -*
    # ---------------------------------------------------------------------------
    RwBool: "extern" = None
    RpTeamPluginAttach(void)

    # ---------------------------------------------------------------------------
    # -   Team functions                                                        -*
    # ---------------------------------------------------------------------------
    extern RpTeam *
    RpTeamCreate(RwUInt32 numOfPlayers, RwUInt32 numOfPlayerElements)

    RwBool: "extern" = None
    RpTeamDestroy(RpTeam * team)

    RwUInt32: "extern" = None
    RpTeamGetNumberOfPlayers(const RpTeam * team)

    RwUInt32: "extern" = None
    RpTeamGetNumberOfElements(const RpTeam * team)

    extern RpTeamDictionary *
    RpTeamGetDictionary(const RpTeam * team)

    extern RpTeam *
    RpTeamSetDictionary(RpTeam * team, RpTeamDictionary * dictionary)

    extern RpTeamPlayer *
    RpTeamGetPlayer(const RpTeam * team, RwUInt32 index)

    extern const RpTeam *
    RpTeamRender(const RpTeam * team, RwUInt32 flags)

    extern RpTeam *
    RpTeamLock(RpTeam * team, RwUInt32 lockMode)

    extern RpTeam *
    RpTeamUnlock(RpTeam * team)

    extern RpTeam *
    RpTeamSetCameraTestSphereCallBack(RpTeam * team, RpTeamCameraTestSphere callBack, RpTeamCameraTestSphereData data)

    extern const RpTeam *
    RpTeamGetCameraTestSphereCallBack(const RpTeam * team, RpTeamCameraTestSphere * callBack, RpTeamCameraTestSphereData * data)

    # ---------------------------------------------------------------------------
    # -   TeamDictionary functions                                              -*
    # ---------------------------------------------------------------------------
    extern RpTeamDictionary *
    RpTeamDictionaryCreate(RwUInt32 numOfDictionaryElements)

    RwBool: "extern" = None
    RpTeamDictionaryDestroy(RpTeamDictionary * dictionary)

    RwUInt32: "extern" = None
    RpTeamDictionaryGetNumOfElements(const RpTeamDictionary * dictionary)

    extern RpTeamDictionary *
    RpTeamDictionarySetElement(RpTeamDictionary * dictionary, RpAtomic * atomic, RpTeamElementType type, RwUInt32 dictionaryIndex)

    extern RpAtomic *
    RpTeamDictionaryGetElement(const RpTeamDictionary * dictionary, RwUInt32 dictionayIndex)

    extern RpTeamDictionary *
    RpTeamDictionarySetLODElement(RpTeamDictionary * dictionary, RpAtomic * atomic, RpTeamElementType type, RwUInt32 lodIndex, RwUInt32 dictionaryIndex)

    extern RpAtomic *
    RpTeamDictionaryGetLODElement(const RpTeamDictionary * dictionary, RwUInt32 lodIndex, RwUInt32 dictionaryIndex)

    extern RpTeamDictionary *
    RpTeamDictionaryInstance(RpTeamDictionary *dictionary)

    # ---------------------------------------------------------------------------
    # -   TeamPlayer functions                                                  -*
    # ---------------------------------------------------------------------------
    extern RpTeamPlayer *
    RpTeamPlayerSetElement(RpTeamPlayer * player, RwUInt32 index, RwUInt32 dictionaryIndex)

    RwUInt32: "extern" = None
    RpTeamPlayerGetElement(const RpTeamPlayer * player, RwUInt32 index)

    extern RpTeamPlayer *
    RpTeamPlayerSetHierarchyFrame(RpTeamPlayer * player, RwFrame * frame)

    extern RwFrame *
    RpTeamPlayerGetHierarchyFrame(const RpTeamPlayer * player)

    extern RpTeamPlayer *
    RpTeamPlayerSetActivity(RpTeamPlayer * player, RwBool active)

    RwBool: "extern" = None

    RpTeamPlayerGetActivity(const RpTeamPlayer * player)

    extern RpTeamPlayer *
    RpTeamPlayerSetRenderCallBack(RpTeamPlayer *player, RpTeamPlayerRenderCallBack preCallBack, RpTeamPlayerRenderCallBack postCallBack, RpTeamRenderData data)

    extern const RpTeamPlayer *
    RpTeamPlayerGetRenderCallBack(const RpTeamPlayer * player, RpTeamPlayerRenderCallBack * preCallBack, RpTeamPlayerRenderCallBack * postCallBack, RpTeamRenderData * data)

    extern RwSphere *
    RpTeamPlayerGetBoundingSphere(RpTeamPlayer * player)

    extern RpTeamPlayer *
    RpTeamPlayerSetShadows(RpTeamPlayer *player, RwBool active)

    RwBool: "extern" = None
    RpTeamPlayerGetShadows(RpTeamPlayer *player)

    # ---------------------------------------------------------------------------
    # -   TeamLOD functions                                                     -*
    # ---------------------------------------------------------------------------
    extern RpTeam *
    RpTeamSetLODCamera(RpTeam * team, RpTeamLODCamera camera)

    extern RpTeam *
    RpTeamSetLODFarRange(RpTeam * team, RwReal farRange)

    extern RpTeam *
    RpTeamSetLODCallBack(RpTeam * team, RpTeamLODCallBack callBack, RpTeamLODData data)

    RpTeamLODCamera: "extern" = None
    RpTeamGetLODCamera(const RpTeam * team)

    RwReal: "extern" = None
    RpTeamGetLODFarRange(const RpTeam * team)

    extern const RpTeam *
    RpTeamGetLODCallBack(const RpTeam * team, RpTeamLODCallBack * callBack, RpTeamLODData * data)

    # ---------------------------------------------------------------------------
    # -   TeamPlayerLOD functions                                               -*
    # ---------------------------------------------------------------------------
    extern RpTeamPlayer *
    RpTeamPlayerSetCurrentLOD(RpTeamPlayer * player, RwUInt32 lod)

    RwUInt32: "extern" = None
    RpTeamPlayerGetCurrentLOD(const RpTeamPlayer * player)

    extern RpTeamPlayer *
    RpTeamPlayerSetSyncLODPerFrame(RpTeamPlayer * player, RwBool syncLODPerFrame)

    RwBool: "extern" = None
    RpTeamPlayerGetSyncLODPerFrame(RpTeamPlayer * player)

    # ---------------------------------------------------------------------------
    # -   TeamShadows functions                                                 -*
    # ---------------------------------------------------------------------------
    extern RpTeam *
    RpTeamSetShadows(RpTeam * team, RpTeamShadows * shadows)

    extern RpTeamShadows *
    RpTeamGetShadows(const RpTeam * team)

    # ---------------------------------------------------------------------------
    # -   TeamMaterial functions                                                -*
    # ---------------------------------------------------------------------------
    extern RpMaterial *
    RpTeamMaterialSetTeamTexture(RpMaterial * material, const RpTeam * team, RwTexture * texture)

    extern RwTexture *
    RpTeamMaterialGetTeamTexture(const RpMaterial * material, const RpTeam * team)

    extern RpMaterial *
    RpTeamMaterialSetPlayerTexture(RpMaterial * material, const RpTeamPlayer * player, RwTexture * texture)

    extern RwTexture *
    RpTeamMaterialGetPlayerTexture(const RpMaterial * material, const RpTeamPlayer * player)

    extern RpMaterial *
    RpTeamMaterialSetPlayerDualTexture(RpMaterial * material, const RpTeamPlayer * player, RwTexture * texture)

    extern RwTexture *
    RpTeamMaterialGetPlayerDualTexture(const RpMaterial * material, const RpTeamPlayer * player)

    # ---------------------------------------------------------------------------
    extern RpMaterial *
    RpTeamMaterialSetPlayerColor(RpMaterial * material, const RpTeamPlayer * player, const RwRGBA * color)

    extern const RwRGBA *
    RpTeamMaterialGetPlayerColor(const RpMaterial * material, const RpTeamPlayer * player)

    # ---------------------------------------------------------------------------
    # -   TeamStream functions                                                  -*
    # ---------------------------------------------------------------------------
    RwUInt32: "extern" = None
    RpTeamStreamGetSize(const RpTeam * team)

    extern RpTeam *
    RpTeamStreamRead(RwStream * stream, RpTeamDictionary * dictionary)

    extern const RpTeam *
    RpTeamStreamWrite(const RpTeam * team, RwStream * stream)

    RwUInt32: "extern" = None
    RpTeamDictionaryStreamGetSize(const RpTeamDictionary * dictionary)

    extern RpTeamDictionary *
    RpTeamDictionaryStreamRead(RwStream * stream)

    extern const RpTeamDictionary *
    RpTeamDictionaryStreamWrite(const RpTeamDictionary * dictionary, RwStream * stream)

    # ---------------------------------------------------------------------------
    # -   Team light functions                                                  -*
    # ---------------------------------------------------------------------------
    extern RpTeam *
    RpTeamSetPersistentLights(RpTeam * team, RpLight * directional, RpLight * ambient)

    extern const RpTeam *
    RpTeamGetPersistentLights(const RpTeam * team, RpLight ** directional, RpLight ** ambient)

    # ---------------------------------------------------------------------------

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RPTEAM_H */
