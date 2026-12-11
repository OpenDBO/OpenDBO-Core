# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/team.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/team.h` (260 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAM_H  (preprocessor? i barely know her)
TEAM_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

from teamtypes import *  # noqa: F403 (it is fine)
from teamoptimize import *  # noqa: F403 (it is fine)
from teamplayer import *  # noqa: F403 (it is fine)
from teamskin import *  # noqa: F403 (it is fine)
from teamdictionary import *  # noqa: F403 (it is fine)
from teamstatic import *  # noqa: F403 (it is fine)
from teammatfx import *  # noqa: F403 (it is fine)
from teammaterial import *  # noqa: F403 (it is fine)
from teampipes import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Platform specific extention -------------------------------------------*
# ===========================================================================

# #if (defined(SKY2_DRVMODEL_H))
from sky2.teamsky import *  # noqa: F403 (it is fine)
from sky2.teamskyrender import *  # noqa: F403 (it is fine)
# #elif (defined(XBOX_DRVMODEL_H))
from xbox.teamxbox import *  # noqa: F403 (it is fine)
from xbox.teamrenderxbox import *  # noqa: F403 (it is fine)
# #elif ((defined(NULL_DRVMODEL_H))    || \
(defined(NULLGCN_DRVMODEL_H)) or \
(defined(NULLSKY_DRVMODEL_H)) or \
(defined(NULLXBOX_DRVMODEL_H)))
from null.teamnull import *  # noqa: F403 (it is fine)
# #elif defined (GCN_DRVMODEL_H)
from gcn.teamgcn import *  # noqa: F403 (it is fine)
from gcn.teamgcnrender import *  # noqa: F403 (it is fine)
# #elif defined (D3D8_DRVMODEL_H)
from d3d8.teamd3d8 import *  # noqa: F403 (it is fine)
from d3d8.teamrenderd3d8 import *  # noqa: F403 (it is fine)
# #elif defined (D3D9_DRVMODEL_H)
from d3d9.teamd3d9 import *  # noqa: F403 (it is fine)
from d3d9.teamrenderd3d9 import *  # noqa: F403 (it is fine)
# #elif defined (OPENGL_DRVMODEL_H)
from opengl.teamopengl import *  # noqa: F403 (it is fine)
from opengl.teamrenderopengl import *  # noqa: F403 (it is fine)
#
# #elif defined (SOFTRAS_DRVMODEL_H)
# #include "softras/.h"
# #else
# #error "unrecognised driver"
# #endif


# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
_rpTeamRenderAtomic = lambda _atomic, _result: None
MACRO_START \
{ \
RWASSERT(None != _atomic); \
# We do not support user render callbacks
\
RWASSERT(None == _atomic.renderCallBack); \
RWASSERT(None != _atomic.pipeline); \
\
_rpTeamPipeOpenGlobalPipe(_atomic.pipeline); \
\
if None != _rpTeamPipeRenderAtomic(_atomic):
    \
{ \
_result = _atomic
\
\
else:
    \
{ \
_result = None; \
\
\
MACRO_STOP

# ===========================================================================
# --- Public Types ----------------------------------------------------------*
# ===========================================================================
class RpTeamLightIndex(IntEnum):
    rpTEAMAMBIENTLIGHT = 0
    rpTEAMDIRECTIONAL1LIGHT = 1
    rpTEAMDIRECTIONAL2LIGHT = 2
    rpTEAMDIRECTIONAL3LIGHT = 3
    rpTEAMDIRECTIONAL4LIGHT = 4
    rpTEAMPOINTLIGHT = 5
    rpTEAMMAXNUMLIGHTS = 6

    rpTEAMLIGHTINDEXFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

# Do not change these enumeration values without considering the ps2
# vu code arrays as they currently match up.
class RpTeamLightType(IntEnum):
    rpTEAMAMBIENTDIRECTIONLIGHTING = 0
    rpTEAMAMBIENT4DIRECTIONLIGHTING = 1
    rpTEAMAMBIENTPOINTLIGHTING = 2

    rpTEAMLIGHTTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpTeamLightType = enum RpTeamLightType

RpTeamFrustumTest = struct RpTeamFrustumTest
struct RpTeamFrustumTest /* 8 bytes total. */
    callBack: "RpTeamCameraTestSphere" = None
    /* 4 bytes. */
    data: "RpTeamCameraTestSphereData" = None
    /* 4 bytes. */

@dataclass  # was a struct
class RpTeam:
    self.list: "RwLLLink" = None
    self.lockFlags: "RwUInt32" = None
    self.data: "RpTeamPlayerData" = None
    self.opData: "RpTeamOptElements" = None
    self.lod: "RpTeamLOD" = None
    self.dictionary: "RpTeamDictionary" = None
    self.selected: "RwUInt32" = None
    /* Selection count for dict elements. */
    self.players: "RpTeamPlayer" = None
    self.shadows: "RpTeamShadows" = None
    # #if(defined(TEAMMATRIXCACHECACHE))
    self.cyclicCache: "SkinCyclicCache" = None
    # #endif
    self.frustumTest: "RpTeamFrustumTest" = None
    # -- Persistent team lights. --
    self.lights = [None] * rpTEAMMAXNUMLIGHTS  # was RpLight[rpTEAMMAXNUMLIGHTS]
    self.lightType: "RpTeamLightType" = None

# ===========================================================================
# --- Public Global Variables -----------------------------------------------*
# ===========================================================================
TeamModule: "RwModuleInfo" = None

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
void: "extern" = None
_rpTeamAddTeamToList(RpTeam *team)

void: "extern" = None
_rpTeamRemoveTeamFromList(RpTeam *team)

RwFrustumTestResult: "extern" = None
_rpTeamCameraCustomTestSphere( const RpTeam *team, RwUInt32 playerIndex, const RwCamera *camera, const RwSphere *sphere, RpTeamCameraTestSphereData data )

extern RxPipeline **
_rpTeamGetRenderPipelines(void)

void: "extern" = None
_rpTeamInstancePipelinesDestroy(void)

extern RxPipeline **
_rpTeamInstancePipelinesCreate(void)

# ===========================================================================
# --- Rendering Functions ---------------------------------------------------*
# ===========================================================================
extern RpAtomic *
_rpTeamShadowRenderAtomic( RpAtomic *atomic, RpTeamPlayer *player )

extern RpAtomic *
_rpTeamPlayerRenderAtomic( RpAtomic *atomic, const RpTeam *team, RpTeamPlayer *player )

extern RpAtomic *
_rpTeamAtomicSetFrame( RpAtomic *atomic, RwFrame *frame )

# ===========================================================================
# --- Overloaded RW functions -----------------------------------------------*
# ===========================================================================
# #if !(defined(TeamFrameGetLTM))
TeamFrameGetLTM = lambda frame: None
def RwFrameGetLTM(frame):
    # #endif /* !(defined(TeamFrameGetLTM)) */

    # #if !(defined(TeamV3dTransformVectors))
    TeamV3dTransformVectors = lambda pointsOut, pointsIn, matrix: None
    def RwV3dTransformVector(pointsOut, pointsIn, matrix):
        # #endif /* !(defined(TeamV3dTransformVectors)) */

        # #if !(defined(TeamV3dTransformPoints))
        TeamV3dTransformPoints = lambda pointsOut, pointsIn, matrix: None
        def RwV3dTransformPoint(pointsOut, pointsIn, matrix):
            # #endif /* !(defined(TeamV3dTransformPoints)) */

            # #if !(defined(TeamMatrixInvert))
            TeamMatrixInvert = lambda matrixOut, matrixIn: None
            def RwMatrixInvert(matrixOut, matrixIn):
                # #endif /* !(defined(TeamMatrixInvert)) */

                # #if !(defined(TeamMatrixMultiply))
                TeamMatrixMultiply = lambda matrix, matrix1, matrix2: None
                def RwMatrixMultiply(matrix, matrix1, matrix2):
                    # #endif /* !(defined(TeamMatrixMultiply)) */

                    # #if !(defined(TeamMatrixCopy))
                    TeamMatrixCopy = lambda matrix1, matrix2: None
                    def RwMatrixCopy(matrix1, matrix2):
                        # #endif /* !(defined(TeamMatrixCopy)) */

                        # #if !(defined(TeamV3dNormalize))
                        TeamV3dNormalize = lambda vectorIn, vectorOut: None
                        def RwV3dNormalize(vectorIn, vectorOut):
                            # #endif /* !(defined(TeamV3dNormalize)) */

                            # ===========================================================================
                            # --- Debugging functions ---------------------------------------------------*
                            # ===========================================================================

                            # #if (defined(TEAMDRAWBOUNDINGSPHERES))

                            void: "extern" = None
_rpTeamDrawAtomicBounds(RpAtomic *atomic)

void: "extern" = None
_rpTeamDrawPlayerBounds(RpTeamPlayer *player)

# #else /* (defined(TEAMDRAWBOUNDINGSPHERES)) */

_rpTeamDrawAtomicBounds = lambda atomic: None
_rpTeamDrawPlayerBounds = lambda player: None

# #endif /* (defined(TEAMDRAWBOUNDINGSPHERES)) */

TEAMCHECKLODATOMICS = True

# #if (defined(TEAMCHECKLODATOMICS))
TEAMCHECKLODATOMIC = lambda atomic: None
if None == atomic:
    continue
# #else /* (defined(TEAMCHECKLODATOMICS)) */
TEAMCHECKLODATOMIC = lambda atomic: None
def RWASSERT(arg0=atomic):
    # #endif /* (defined(TEAMCHECKLODATOMICS)) */

    # ---------------------------------------------------------------------------

    # #if !(defined(RWDEBUG))
    TEAMINLINE = __inline
    # #else /* !(defined(RWDEBUG)) */
    TEAMINLINE = True
    # #endif /* !(defined(RWDEBUG)) */

    # ---------------------------------------------------------------------------

    # #endif /* TEAM_H */
