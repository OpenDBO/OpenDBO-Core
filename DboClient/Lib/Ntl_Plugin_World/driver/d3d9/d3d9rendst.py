# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9rendst.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9rendst.c` (3138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9rendst.c                                                    *
# *
# Purpose : Renderstates.                                                 *
# *

#
# Includes
import d3d9  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from baresour import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)
from p2stdcls import *  # noqa: F403 (it is fine)

from drvfns import *  # noqa: F403 (it is fine)
from d3d9device import *  # noqa: F403 (it is fine)
from d3d9rendst import *  # noqa: F403 (it is fine)
from d3d9raster import *  # noqa: F403 (it is fine)
from d3d92drend import *  # noqa: F403 (it is fine)

# #if defined( RWMETRICS )  (preprocessor? i barely know her)
from d3d9metric import *  # noqa: F403 (it is fine)
# #endif /* defined( RWMETRICS ) */

# #if defined( RWDEBUG )
from d3d9convrt import *  # noqa: F403 (it is fine)
# #endif

#
# Local Defines

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))
FLOATASDWORD = lambda fvariable: (*((const DWORD *)&(fvariable)))

CONVERTTOZDEVICE = lambda zvalue, nearPlane, farPlane: (((zvalue - nearPlane) * farPlane) / ((farPlane - nearPlane) * zvalue))
CONVERTTOZDEVICEPARALLEL = lambda zvalue, nearPlane, farPlane: ((zvalue - nearPlane) / (farPlane - nearPlane))

CONSTTEXTUREGETANISOT = lambda tex: None
(*(((tex) + D3D9AnisotTextureOffset)))


COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0/ 255.0 */

#
# Global Types
D3D9UnionParam = union D3D9UnionParam
class D3D9UnionParam:
    self.BlendFunction: "RwBlendFunction" = None
    self.Bool: "RwBool" = None
    self.CullMode: "RwCullMode" = None
    self.FogType: "RwFogType" = None
    self.Int32: "RwInt32" = None
    self.RasterPtr: "RwRaster" = None
    self.RealPtr: "RwReal" = None
    self.ShadeMode: "RwShadeMode" = None
    self.StencilFunction: "RwStencilFunction" = None
    self.StencilOperation: "RwStencilOperation" = None
    self.TextureAddressMode: "RwTextureAddressMode" = None
    self.TextureFilterMode: "RwTextureFilterMode" = None
    self.UInt32: "RwUInt32" = None
    self.VoidPtr: "void" = None
    self.AlphaTestFunction: "RwAlphaTestFunction" = None

_rwD3D9StageStateCache = struct _rwD3D9StageStateCache
@dataclass  # was a struct
class _rwD3D9StageStateCache:
    self.curTexRaster: "RwRaster" = None
    self.texAddressU: "RwTextureAddressMode" = None
    self.texAddressV: "RwTextureAddressMode" = None
    self.filterMode: "RwTextureFilterMode" = None
    self.borderColor: "RwUInt32" = None
    self.maxAnisotropy: "RwInt32" = None

_rwD3D9StateCache = struct _rwD3D9StateCache
@dataclass  # was a struct
class _rwD3D9StateCache:
    # Z Buffer
    self.zWriteEnable: "RwBool" = None
    self.zTestEnable: "RwBool" = None

    # Stencil Buffer
    self.stencilEnable: "RwBool" = None
    self.stencilFailOp: "RwStencilOperation" = None
    self.stencilZFailOp: "RwStencilOperation" = None
    self.stencilPassOp: "RwStencilOperation" = None
    self.stencilFunction: "RwStencilFunction" = None
    self.stencilRef: "RwInt32" = None
    self.stencilMask: "RwInt32" = None
    self.stencilWriteMask: "RwInt32" = None

    # Alpha blending
    self.vertexAlphaBlendEnable: "RwBool" = None
    self.textureAlphaBlendEnable: "RwBool" = None

    # Culling mode
    self.cullMode: "RwCullMode" = None

    # Fog
    self.fogEnable: "RwBool" = None
    self.fogType: "RwFogType" = None
    self.fogDensity: "RwReal" = None
    self.fogColor: "RwUInt32" = None

    # Shading mode
    self.shadeMode: "RwShadeMode" = None

    # Texturing stuff
    self.stage = [None] * RWD3D9_MAX_TEXTURE_STAGES  # was _rwD3D9StageStateCache[RWD3D9_MAX_TEXTURE_STAGES]

    # SRC, DST blending modes
    self.srcBlend: "RwBlendFunction" = None
    self.dstBlend: "RwBlendFunction" = None

    # Alpha Test
    self.alphaTestFunction: "RwAlphaTestFunction" = None
    self.alphaTestEnable: "RwBool" = None

#
# Globals (across program)

_RwD3D9StateCache: "_rwD3D9StateCache" = None

D3D9AnisotTextureOffset = 0
/* 0 means deactivated */

# Anisotropy applied to every linear mipmapped texture that has no level of
# its own (graphics option); 1 means off
D3D9ForcedAnisotropy = 1

#
# Local (static) Globals

NUMSHADEMODES = 3
static const D3DSHADEMODE _RwD3D9ShadeModeConvTable[NUMSHADEMODES] =
    (D3DSHADEMODE)0,
    D3DSHADE_FLAT,
    D3DSHADE_GOURAUD

NUMFOGMODES = 4
static const D3DFOGMODE _RwD3D9FogConvTable[NUMFOGMODES] =
    D3DFOG_NONE,
    D3DFOG_LINEAR,
    D3DFOG_EXP,
    D3DFOG_EXP2

NUMBLENDMODES = 12
static const D3DBLEND _RwD3D9BlendConvTable[NUMBLENDMODES] =
    (D3DBLEND)0,
    D3DBLEND_ZERO,
    D3DBLEND_ONE,
    D3DBLEND_SRCCOLOR,
    D3DBLEND_INVSRCCOLOR,
    D3DBLEND_SRCALPHA,
    D3DBLEND_INVSRCALPHA,
    D3DBLEND_DESTALPHA,
    D3DBLEND_INVDESTALPHA,
    D3DBLEND_DESTCOLOR,
    D3DBLEND_INVDESTCOLOR,
    D3DBLEND_SRCALPHASAT

NUMADDRESSMODES = 5
static const D3DTEXTUREADDRESS _RwD3D9AddressConvTable[NUMADDRESSMODES] =
    (D3DTEXTUREADDRESS)0,
    D3DTADDRESS_WRAP,
    D3DTADDRESS_MIRROR,
    D3DTADDRESS_CLAMP,
    D3DTADDRESS_BORDER

_rwFilterParams = struct __rwFilterParams
@dataclass  # was a struct
class __rwFilterParams:
    self.minmag: "D3DTEXTUREFILTERTYPE" = None
    self.mip: "D3DTEXTUREFILTERTYPE" = None

NUMFILTERMODES = 7
static const _rwFilterParams _RwD3D9FilterModeConvTable[NUMFILTERMODES + NUMFILTERMODES] =
    # Anisotropic modes

NUMCULLMODES = 4
static const D3DCULL _RwD3D9CullModeConvTable[NUMCULLMODES] =
    (D3DCULL)0,
    D3DCULL_NONE,
    D3DCULL_CW,
    D3DCULL_CCW

NUMSTENCILOPERATIONS = 9
static const D3DSTENCILOP _RwD3D9StencilOpConvTable[NUMSTENCILOPERATIONS] =
    (D3DSTENCILOP)0,
    D3DSTENCILOP_KEEP,
    D3DSTENCILOP_ZERO,
    D3DSTENCILOP_REPLACE,
    D3DSTENCILOP_INCRSAT,
    D3DSTENCILOP_DECRSAT,
    D3DSTENCILOP_INVERT,
    D3DSTENCILOP_INCR,
    D3DSTENCILOP_DECR

NUMCMPFUNCTIONS = 9
static const D3DCMPFUNC _RwD3D9CmpFuncConvTable[NUMCMPFUNCTIONS] =
    (D3DCMPFUNC)0,
    D3DCMP_NEVER,
    D3DCMP_LESS,
    D3DCMP_EQUAL,
    D3DCMP_LESSEQUAL,
    D3DCMP_GREATER,
    D3DCMP_NOTEQUAL,
    D3DCMP_GREATEREQUAL,
    D3DCMP_ALWAYS

#
# Render States Cache
MAX_RENDERSTATE_CACHE = 210

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    value: "RwUInt32" = None
    changed: "RwBool" = None

RenderStateCache = [None] * MAX_RENDERSTATE_CACHE  # was RxStateCache[MAX_RENDERSTATE_CACHE]

RenderStateD3D = [None] * MAX_RENDERSTATE_CACHE  # was RwUInt32[MAX_RENDERSTATE_CACHE]

NumRenderStateChanges = 0
RenderStateChanges = [None] * MAX_RENDERSTATE_CACHE  # was D3DRENDERSTATETYPE[MAX_RENDERSTATE_CACHE]

# #if defined(RWDEBUG)
RedundantRenderStates = 0
# #endif /* defined(RWDEBUG) */

FORCE_RENDERSTATE = lambda state, newvalue: None
{ \
RenderStateCache[state].value = newvalue
\
if not RenderStateCache[state].changed:
    \
{ \
RenderStateCache[state].changed = True
\
RWASSERT(NumRenderStateChanges < MAX_RENDERSTATE_CACHE); \
RenderStateChanges[NumRenderStateChanges += 1] = state
\
\

#
# Texture Stage States Cache
MAX_TEXTURESTAGESTATE_CACHE = 33

static RxStateCache TextureStageStateCache[RWD3D9_MAX_TEXTURE_STAGES][MAX_TEXTURESTAGESTATE_CACHE]

static RwUInt32 TextureStageStateD3D[RWD3D9_MAX_TEXTURE_STAGES][MAX_TEXTURESTAGESTATE_CACHE]

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    stage: "RwUInt32" = None
    type: "D3DTEXTURESTAGESTATETYPE" = None

NumTextureStageStateChanges = 0
TextureStageStateChanges = [None] * RWD3D9_MAX_TEXTURE_STAGES * MAX_TEXTURESTAGESTATE_CACHE  # was RxTextureStageChangeType[RWD3D9_MAX_TEXTURE_STAGES * MAX_TEXTURESTAGESTATE_CACHE]

# #if defined(RWDEBUG)
RedundantTextureStagesStates = 0
# #endif /* defined(RWDEBUG) */

#
# Sampler Stage States Cache
MAX_SAMPLERSTAGESTATE_CACHE = 14

static RwUInt32 SamplerStageStateD3D[RWD3D9_MAX_TEXTURE_STAGES][MAX_SAMPLERSTAGESTATE_CACHE]

# #if defined( RWMETRICS )
FORCE_SAMPLERSTATE = lambda stage, type, newvalue: None
{ \
SamplerStageStateD3D[stage][type] = newvalue
\
IDirect3DDevice9_SetSamplerState(_RwD3DDevice, stage, type, newvalue); \
_rwD3D9MetricsGet().numSamplerStageStateChanges += 1; \
# #else
FORCE_SAMPLERSTATE = lambda stage, type, newvalue: None
{ \
SamplerStageStateD3D[stage][type] = newvalue
\
IDirect3DDevice9_SetSamplerState(_RwD3DDevice, stage, type, newvalue); \
# #endif



#
# Material cache
LastMaterial: "D3DMATERIAL9" = None

LastMaterialFlags = 0
LastMaterialColor = 0
LastMaterialDiffuse = 0.0
LastMaterialAmbient = 0.0
LastMaterialAmbientSaturated: "RwRGBAReal" = None

#
# D3D9MemEqual
#
RwBool: "__inline" = None
def D3D9MemEqual(buff0, buff1, sizeBytes):
    RWFUNCTION(RWSTRING("D3D9MemEqual"))

    RWASSERT((sizeBytes % 4) == 0)

    sizeBytes /= 4

    while sizeBytes:
        if *buff0 != *buff1:
            RWRETURN(False)

        buff0 += 1
        buff1 += 1
        sizeBytes -= 1

    RWRETURN(True)

#
# D3D9RenderStateCacheClear
#
void: "static" = None
def D3D9RenderStateCacheClear():
    state: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9RenderStateCacheClear"))

    memset(RenderStateD3D, 0xffffffff, MAX_RENDERSTATE_CACHE * len(RwUInt32))

    # Change special values
    RenderStateD3D[D3DRS_FOGCOLOR] = 0
    RenderStateD3D[D3DRS_AMBIENT] = 0
    RenderStateD3D[D3DRS_STENCILMASK] = 0
    RenderStateD3D[D3DRS_STENCILWRITEMASK] = 0

    # Initialize the cache
    for state in range(0, MAX_RENDERSTATE_CACHE):
        RenderStateCache[state].value = RenderStateD3D[state]
        RenderStateCache[state].changed = False

    NumRenderStateChanges = 0

    # #if defined(RWDEBUG)
    RedundantRenderStates = 0
    # #endif /* defined(RWDEBUG) */

    RWRETURNVOID()

#
# D3D9TextureStageStateCacheClear
#

void: "static" = None
def D3D9TextureStageStateCacheClear():
    RwUInt32 stage, type

    RWFUNCTION(RWSTRING("D3D9TextureStageStateCacheClear"))

    memset(TextureStageStateD3D, 0xffffffff, RWD3D9_MAX_TEXTURE_STAGES * MAX_TEXTURESTAGESTATE_CACHE * len(RwUInt32))

    # Initialize the cache
    for stage in range(0, RWD3D9_MAX_TEXTURE_STAGES):
        for type in range(0, MAX_TEXTURESTAGESTATE_CACHE):
            TextureStageStateCache[stage][type].value=0xffffffff
            TextureStageStateCache[stage][type].changed=False

    NumTextureStageStateChanges = 0

    # #if defined(RWDEBUG)
    RedundantTextureStagesStates = 0
    # #endif /* defined(RWDEBUG) */

    RWRETURNVOID()

#
# D3D9SamplerStageStateCacheClear
#
void: "static" = None
def D3D9SamplerStageStateCacheClear():
    RWFUNCTION(RWSTRING("D3D9SamplerStageStateCacheClear"))

    memset(SamplerStageStateD3D, 0xffffffff, RWD3D9_MAX_TEXTURE_STAGES * MAX_SAMPLERSTAGESTATE_CACHE * len(RwUInt32))

    RWRETURNVOID()

#
# D3D9ClearCacheMaterials
#
# On entry   : none
#
void: "static" = None
def D3D9ClearCacheMaterials():
    RWFUNCTION(RWSTRING("D3D9ClearCacheMaterials"))

    memset(LastMaterial, 0, len(D3DMATERIAL9))

    LastMaterialFlags = 0
    LastMaterialColor = 0
    LastMaterialDiffuse = 0.0
    LastMaterialAmbient = 0.0
    LastMaterialAmbientSaturated.red = 0.0
    LastMaterialAmbientSaturated.green = 0.0
    LastMaterialAmbientSaturated.blue = 0.0

    RWRETURNVOID()

# Optional pre-draw hook, called at the end of _rwD3D9RenderStateFlushCache, that is before
# every draw (the driver, its draw macros and the RW plugins all flush first). Installed only
# around the draws an effect wants to change (soft particles); NULL otherwise.
void (*_rwD3D9PreDrawHook)(void) = None

#
# _rwD3D9RenderStateFlushCache
#
void
_rwD3D9RenderStateFlushCache()
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateFlushCache"))

    if NumRenderStateChanges:
        n: "RwUInt32" = None
        # #if defined( RWMETRICS )
        numRenderStateChangesNotRedundant = NumRenderStateChanges
        # #endif

        n = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            stateChanged = RenderStateChanges[n]
            newValue = RenderStateCache[stateChanged].value

            RenderStateCache[stateChanged].changed = False

            if RenderStateD3D[stateChanged] != newValue:
                RenderStateD3D[stateChanged] = newValue

                IDirect3DDevice9_SetRenderState(_RwD3DDevice, stateChanged, newValue)
            else:
                # #if defined(RWDEBUG)
                RedundantRenderStates += 1
                # #endif /* defined(RWDEBUG) */

                # #if defined( RWMETRICS )
                numRenderStateChangesNotRedundant -= 1
                # #endif
        while n += 1 < NumRenderStateChanges:

            # #if defined( RWMETRICS )
            _rwD3D9MetricsGet().numRenderStateChanges += numRenderStateChangesNotRedundant
        # #endif

        NumRenderStateChanges = 0

    if NumTextureStageStateChanges:
        n: "RwUInt32" = None
        # #if defined( RWMETRICS )
        numTextureStageStateChangesNotRedundant = NumTextureStageStateChanges
        # #endif

        n = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            stage = TextureStageStateChanges[n].stage
            type = TextureStageStateChanges[n].type
            newValue = TextureStageStateCache[stage][type].value

            TextureStageStateCache[stage][type].changed = False

            if TextureStageStateD3D[stage][type] != newValue:
                TextureStageStateD3D[stage][type] = newValue

                IDirect3DDevice9_SetTextureStageState(_RwD3DDevice, stage, type, newValue)
            else:
                # #if defined(RWDEBUG)
                RedundantTextureStagesStates += 1
                # #endif /* defined(RWDEBUG) */

                # #if defined( RWMETRICS )
                numTextureStageStateChangesNotRedundant -= 1
                # #endif
        while n += 1 < NumTextureStageStateChanges:

            # #if defined( RWMETRICS )
            _rwD3D9MetricsGet().numTextureStageStateChanges += numTextureStageStateChangesNotRedundant
        # #endif

        NumTextureStageStateChanges = 0

    # #if defined(RWDEBUG)
    RedundantRenderStates=0

    RedundantTextureStagesStates=0
    # #endif /* defined(RWDEBUG) */

    if _rwD3D9PreDrawHook != None:
        _rwD3D9PreDrawHook()

    RWRETURNVOID()

#
# \ingroup d3d9renderstates
# \ref RwD3D9SetRenderState sets a device renderstate parameter.
#
# It is preferred that this utility function is used rather than the D3D9
# API function IDirect3DDevice9::SetRenderState since RenderWare can
# optimize performance using it's internal cache. See \ref d3d9cache.
#
# \param state Device state variable that is being modified. This parameter
# can be any member of the D3DRENDERSTATETYPE enumerated type.
# \param value New value for the device renderstate to be set.
# The meaning of this parameter is dependent on the value specified
# for \e state.
#
# \see RwD3D9GetRenderState
# \see RwD3D9SetSamplerState
# \see RwD3D9GetSamplerStageState
# \see RwD3D9SetTextureStageState
# \see RwD3D9GetTextureStageState
#
void
def RwD3D9SetRenderState(state, value):
    RWAPIFUNCTION(RWSTRING("RwD3D9SetRenderState"))

    RWASSERT(state < MAX_RENDERSTATE_CACHE)

    if RenderStateCache[state].value != value:
        RenderStateCache[state].value = value

        if not RenderStateCache[state].changed:
            RenderStateCache[state].changed = True

            RWASSERT(NumRenderStateChanges < MAX_RENDERSTATE_CACHE)
            RenderStateChanges[NumRenderStateChanges += 1] =
            state
        # #if defined(RWDEBUG)
        else:
            RedundantRenderStates += 1
        # #endif /* defined(RWDEBUG) */
    # #if defined(RWDEBUG)
    else:
        RedundantRenderStates += 1
    # #endif /* defined(RWDEBUG) */

    RWRETURNVOID()

#
# \ingroup d3d9renderstates
# \ref RwD3D9GetRenderState retrieves a renderstate value.
#
# It is preferred that this utility function is used rather than the D3D9
# API function IDirect3DDevice9::GetRenderState since RenderWare can
# optimize performance using it's internal cache. See \ref d3d9cache.
#
# \param state Device state variable that is being queried. This parameter
# can be any member of the D3DRENDERSTATETYPE enumerated type.
# \param value Void pointer to a variable that receives the value of
# the queried renderstate variable when the function returns.
#
# \see RwD3D9SetRenderState
# \see RwD3D9SetSamplerState
# \see RwD3D9GetSamplerStageState
# \see RwD3D9SetTextureStageState
# \see RwD3D9GetTextureStageState
#
void
def RwD3D9GetRenderState(state, value):
    RWAPIFUNCTION(RWSTRING("RwD3D9GetRenderState"))

    RWASSERT(state < MAX_RENDERSTATE_CACHE)

    *(value) = RenderStateCache[state].value

    RWRETURNVOID()

#
# \ingroup d3d9renderstates
# \ref RwD3D9SetTextureStageState sets the state value for the currently
# assigned texture in the specified stage.
#
# It is preferred that this utility function is used rather than the D3D9
# API function IDirect3DDevice9::SetTextureStageState since RenderWare can
# optimize performance using it's internal cache. See \ref d3d9cache.
#
# \param stage Stage identifier of the texture for which the state value
# is set. Stage identifiers are zero-based. Devices can have up to 8
# textures set, so the maximum value allowed for \e stage is 7.
# \param type Texture state to set. This parameter can be any member
# of the D3DTEXTURESTAGESTATETYPE enumerated type.
# \param value State value to set. The meaning of this value is determined
# by the \e type parameter.
#
# \see RwD3D9SetSamplerState
# \see RwD3D9GetSamplerStageState
# \see RwD3D9GetTextureStageState
# \see RwD3D9SetTexture
# \see RwD3D9SetRenderState
# \see RwD3D9GetRenderState
#
void
def RwD3D9SetTextureStageState(stage, type, value):
    RWAPIFUNCTION(RWSTRING("RwD3D9SetTextureStageState"))

    RWASSERT((stage < RWD3D9_MAX_TEXTURE_STAGES) and (type < MAX_TEXTURESTAGESTATE_CACHE))

    if TextureStageStateCache[stage][type].value != value:
        TextureStageStateCache[stage][type].value = value

        if not TextureStageStateCache[stage][type].changed:
            TextureStageStateCache[stage][type].changed = True

            RWASSERT(NumTextureStageStateChanges < (RWD3D9_MAX_TEXTURE_STAGES * MAX_TEXTURESTAGESTATE_CACHE))

            TextureStageStateChanges[NumTextureStageStateChanges].stage =
            stage
            TextureStageStateChanges[NumTextureStageStateChanges].type =
            type
            NumTextureStageStateChanges += 1
        # #if defined(RWDEBUG)
        else:
            RedundantTextureStagesStates += 1
        # #endif /* defined(RWDEBUG) */
    # #if defined(RWDEBUG)
    else:
        RedundantTextureStagesStates += 1
    # #endif /* defined(RWDEBUG) */

    RWRETURNVOID()

#
# \ingroup d3d9renderstates
# \ref RwD3D9GetTextureStageState retrieves a state value for an assigned
# texture in the specified stage.
#
# It is preferred that this utility function is used rather than the D3D9
# API function IDirect3DDevice9::GetTextureStageState since RenderWare can
# optimize performance using it's internal cache. See \ref d3d9cache.
#
# \param stage Stage identifier of the texture for which the state value
# is retrieved. Stage identifiers are zero-based. Devices can have up to 8
# textures set, so the maximum value allowed for \e stage is 7.
# \param type Texture state to retrieve. This parameter can be any member
# of the D3DTEXTURESTAGESTATETYPE enumerated type.
# \param value Void pointer to a variable to fill with the retrieved state
# value. The meaning of the retrieved value is determined by the \e type parameter.
#
# \see RwD3D9SetTextureStageState
# \see RwD3D9SetTexture
# \see RwD3D9SetRenderState
# \see RwD3D9GetRenderState
# \see RwD3D9SetSamplerState
# \see RwD3D9GetSamplerStageState
#
void
def RwD3D9GetTextureStageState(stage, type, value):
    RWAPIFUNCTION(RWSTRING("RwD3D9GetTextureStageState"))

    RWASSERT((stage < RWD3D9_MAX_TEXTURE_STAGES) and (type <MAX_TEXTURESTAGESTATE_CACHE))

    *(value) = TextureStageStateCache[stage][type].value

    RWRETURNVOID()

#
# \ingroup d3d9renderstates
# \ref RwD3D9SetSamplerState sets the sampler state value for the currently
# assigned texture in the specified stage.
#
# It is preferred that this utility function is used rather than the D3D9
# API function IDirect3DDevice9::SetSamplerStageState since RenderWare can
# optimize performance using it's internal cache. See \ref d3d9cache.
#
# \param stage Stage identifier of the texture for which the state value
# is set. Stage identifiers are zero-based. Devices can have up to 8
# textures set, so the maximum value allowed for \e stage is 7.
# \param type Sampler state to set. This parameter can be any member
# of the D3DSAMPLERSTATETYPE enumerated type.
# \param value State value to set. The meaning of this value is determined
# by the \e type parameter.
#
# \see RwD3D9GetSamplerState
# \see RwD3D9SetTextureStageState
# \see RwD3D9GetTextureStageState
# \see RwD3D9SetTexture
# \see RwD3D9SetRenderState
# \see RwD3D9GetRenderState
#
void
def RwD3D9SetSamplerState(stage, type, value):
    RWAPIFUNCTION(RWSTRING("RwD3D9SetSamplerState"))

    RWASSERT((stage < RWD3D9_MAX_TEXTURE_STAGES) and (type < MAX_SAMPLERSTAGESTATE_CACHE))

    if SamplerStageStateD3D[stage][type] != value:
        SamplerStageStateD3D[stage][type] = value

        IDirect3DDevice9_SetSamplerState(_RwD3DDevice, stage, type, value)

        # #if defined( RWMETRICS )
        _rwD3D9MetricsGet().numSamplerStageStateChanges += 1
        # #endif

    RWRETURNVOID()

#
# \ingroup d3d9renderstates
# \ref RwD3D9GetSamplerState retrieves a state value for an assigned
# sampler in the specified stage.
#
# It is preferred that this utility function is used rather than the D3D9
# API function IDirect3DDevice9::GetSamplerStageState since RenderWare can
# optimize performance using it's internal cache. See \ref d3d9cache.
#
# \param stage Stage identifier of the texture for which the sampler state value
# is retrieved. Stage identifiers are zero-based. Devices can have up to 8
# textures set, so the maximum value allowed for \e stage is 7.
# \param type Sampler state to retrieve. This parameter can be any member
# of the D3DSAMPLERSTATETYPE enumerated type.
# \param value Void pointer to a variable to fill with the retrieved state
# value. The meaning of the retrieved value is determined by the \e type parameter.
#
# \see RwD3D9SetTextureStageState
# \see RwD3D9SetTexture
# \see RwD3D9SetRenderState
# \see RwD3D9GetRenderState
# \see RwD3D9SetSamplerState
# \see RwD3D9GetTextureStageState
#
void
def RwD3D9GetSamplerState(stage, type, value):
    RWAPIFUNCTION(RWSTRING("RwD3D9GetSamplerState"))

    RWASSERT((stage < RWD3D9_MAX_TEXTURE_STAGES) and (type <MAX_SAMPLERSTAGESTATE_CACHE))

    *(value) = SamplerStageStateD3D[stage][type]

    RWRETURNVOID()

#
# _rwD3D9ForceRenderState
void
_rwD3D9ForceRenderState(RwUInt32 state, RwUInt32 value)
    RWFUNCTION(RWSTRING("_rwD3D9ForceRenderState"))
    RWASSERT(state < MAX_RENDERSTATE_CACHE)

    RenderStateCache[state].value = value
    RenderStateD3D[state] = value

    IDirect3DDevice9_SetRenderState(_RwD3DDevice, state, value)

    # #if defined( RWMETRICS )
    _rwD3D9MetricsGet().numRenderStateChanges += 1
    # #endif

    RWRETURNVOID()

#
# _rwD3D9ForceTextureStageState
void
_rwD3D9ForceTextureStageState(RwUInt32 stage, RwUInt32 type, RwUInt32 value)
    RWFUNCTION(RWSTRING("_rwD3D9ForceTextureStageState"))
    RWASSERT((stage < RWD3D9_MAX_TEXTURE_STAGES) and (type < MAX_TEXTURESTAGESTATE_CACHE))

    TextureStageStateCache[stage][type].value = value
    TextureStageStateD3D[stage][type] = value

    IDirect3DDevice9_SetTextureStageState(_RwD3DDevice, stage, type, value)

    # #if defined( RWMETRICS )
    _rwD3D9MetricsGet().numTextureStageStateChanges += 1
    # #endif

    RWRETURNVOID()

#
# _rwD3D9ForceSamplerState
void
_rwD3D9ForceSamplerState(RwUInt32 stage, RwUInt32 type, RwUInt32 value)
    RWFUNCTION(RWSTRING("_rwD3D9ForceSamplerState"))
    RWASSERT((stage < RWD3D9_MAX_TEXTURE_STAGES) and (type <MAX_SAMPLERSTAGESTATE_CACHE))

    SamplerStageStateD3D[stage][type] = value

    IDirect3DDevice9_SetSamplerState(_RwD3DDevice, stage, type, value)

    # #if defined( RWMETRICS )
    _rwD3D9MetricsGet().numSamplerStageStateChanges += 1
    # #endif

    RWRETURNVOID()

#
# \ingroup rwengined3d9
# \ref RwD3D9SetMaterial sets the material properties to be used in
# subsequent rendering operations.
#
# It is preferred that this utility function is used rather than the D3D9
# API function IDirect3DDevice9::SetMaterial since RenderWare can
# optimize performance using it's internal cache. See \ref d3d9cache.
#
# \param material Void pointer to a D3DMATERIAL9 structure, describing
# the material properties to set.
#
# \return TRUE if the material was set, FALSE otherwise.
#
RwBool
def RwD3D9SetMaterial(material):
    RWAPIFUNCTION(RWSTRING("RwD3D9SetMaterial"))

    if not D3D9MemEqual ((const RwUInt32 *) LastMaterial, material, len(D3DMATERIAL9)):
        hr: "HRESULT" = None

        memcpy(LastMaterial, material, len(D3DMATERIAL9))

        LastMaterialFlags = 0

        hr =
        DXCHECK(IDirect3DDevice9_SetMaterial(_RwD3DDevice, material))

        # #if defined( RWMETRICS )
        _rwD3D9MetricsGet().numMaterialChanges += 1
        # #endif

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# \ingroup rwengined3d9
# \ref RwD3D9SetClipPlane sets the coefficients of a user-defined
# clipping plane.
#
# The coefficients that this method sets take the form of the general
# plane equation. If the values in \e plane were labeled
# A, B, C, and D in the order that they appear in \ref RwV4d,
# they would fit into the general plane equation so that Ax + By + Cz + Dw = 0.
# A point with homogeneous coordinates (x, y, z, w) is visible in the
# half space of the plane if Ax + By + Cz + Dw >= 0. Points that exist
# behind the clipping plane are clipped from the scene. When the fixed
# function pipeline is used the plane equations are assumed to be in world space.
# When the programmable pipeline is used the plane equations are assumed
# to be in the clipping space (the same space as output vertices).
#
# \note This method does not enable the clipping plane equation being set.
# To enable a clipping plane, set the corresponding bit in the value applied
# to the D3DRS_CLIPPLANEENABLE render state. It is highly recomended to disable
# the clipping plane when it is no longer useful.
#
# \param index Index of the clipping plane for which the plane equation
# coefficients are to be set.
# \param plane Pointer to a \ref RwV4d that represent the clipping plane
# coefficients to be set, in the form of the general plane equation.
#
# \return TRUE if the clip plane was set, FALSE otherwise.
#
# \see RwD3D9SetRenderState
#
RwBool
def RwD3D9SetClipPlane(index, plane):
    hr: "HRESULT" = None

    RWAPIFUNCTION(RWSTRING("RwD3D9SetClipPlane"))

    RWASSERT(index < _RwD3D9DeviceCaps.MaxUserClipPlanes)

    hr = IDirect3DDevice9_SetClipPlane(_RwD3DDevice, index, plane)

    RWRETURN(SUCCEEDED(hr))


#
# \ingroup rwengined3d9
# \ref RwD3D9SetSurfaceProperties sets the surface properties to be used in
# subsequent rendering operations.
#
# This function internally converts the RenderWare \ref RwSurfaceProperties
# to the equivalent D3D9 D3DMATERIAL9 structure, and sets this as the current
# material for subsequent rendering operations.
#
# \param surfaceProps Pointer to a \ref RwSurfaceProperties structure
# with the surface properties to be set.
# \param color Pointer to a \ref RwRGBA structure
# with the color to be set.
# \param flags Geometry flags.
#
# \return TRUE if the surface properties were set, FALSE otherwise.
#
RwBool
def RwD3D9SetSurfaceProperties(surfaceProps, color, flags):
    RWAPIFUNCTION(RWSTRING("RwD3D9SetSurfaceProperties"))
    RWASSERT(surfaceProps != None)
    RWASSERT(color != None)
    RWASSERT((flags & rxGEOMETRY_LIGHT) != 0)

    # Keep only useful flags
    flags &= (rxGEOMETRY_MODULATE | rxGEOMETRY_PRELIT)

    if FLOATASINT(LastMaterialDiffuse) != FLOATASINT(surfaceProps.diffuse) or FLOATASINT(LastMaterialAmbient) != FLOATASINT(surfaceProps.ambient) or LastMaterialColor != *(color) or LastMaterialFlags != flags or FLOATASINT(LastMaterialAmbientSaturated.red) != FLOATASINT(AmbientSaturated.red) or FLOATASINT(LastMaterialAmbientSaturated.green) != FLOATASINT(AmbientSaturated.green) or FLOATASINT(LastMaterialAmbientSaturated.blue) != FLOATASINT(AmbientSaturated.blue):
        hr: "HRESULT" = None

        LastMaterialDiffuse = surfaceProps.diffuse
        LastMaterialAmbient = surfaceProps.ambient
        LastMaterialColor = *(color)
        LastMaterialFlags = flags
        LastMaterialAmbientSaturated.red = AmbientSaturated.red
        LastMaterialAmbientSaturated.green = AmbientSaturated.green
        LastMaterialAmbientSaturated.blue = AmbientSaturated.blue

        if (flags & rxGEOMETRY_MODULATE) and *(color) != 0xffffffff:
            coef: "RwReal" = None

            coef = surfaceProps.diffuse * COLORSCALAR

            LastMaterial.Diffuse.r = (color.red) * coef
            LastMaterial.Diffuse.g = (color.green) * coef
            LastMaterial.Diffuse.b = (color.blue) * coef
            LastMaterial.Diffuse.a = (color.alpha) * COLORSCALAR

            coef = surfaceProps.ambient * COLORSCALAR

            if flags & rxGEOMETRY_PRELIT:
                RwD3D9SetRenderState(D3DRS_AMBIENT, ((((color.alpha)<<24)|((color.red)<<16)|((color.green)<<8)|(color.blue))))
                RwD3D9SetRenderState(D3DRS_COLORVERTEX, True)
                RwD3D9SetRenderState(D3DRS_AMBIENTMATERIALSOURCE, D3DMCS_COLOR1)
                RwD3D9SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)

                LastMaterial.Ambient.r = 0.0
                LastMaterial.Ambient.g = 0.0
                LastMaterial.Ambient.b = 0.0
                LastMaterial.Ambient.a = 1.0

                LastMaterial.Emissive.r = (color.red) * AmbientSaturated.red * coef
                LastMaterial.Emissive.g = (color.green) * AmbientSaturated.green * coef
                LastMaterial.Emissive.b = (color.blue) * AmbientSaturated.blue * coef
                LastMaterial.Emissive.a = 1.0
            else:
                RwD3D9SetRenderState(D3DRS_AMBIENT, 0xffffffff)
                RwD3D9SetRenderState(D3DRS_COLORVERTEX, False)
                RwD3D9SetRenderState(D3DRS_AMBIENTMATERIALSOURCE, D3DMCS_MATERIAL)
                RwD3D9SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)

                LastMaterial.Ambient.r = (color.red) * AmbientSaturated.red * coef
                LastMaterial.Ambient.g = (color.green) * AmbientSaturated.green * coef
                LastMaterial.Ambient.b = (color.blue) * AmbientSaturated.blue * coef
                LastMaterial.Ambient.a = 1.0

                LastMaterial.Emissive.r = 0.0
                LastMaterial.Emissive.g = 0.0
                LastMaterial.Emissive.b = 0.0
                LastMaterial.Emissive.a = 1.0
        else:
            LastMaterial.Diffuse.b = LastMaterial.Diffuse.g =
            LastMaterial.Diffuse.r = surfaceProps.diffuse

            LastMaterial.Diffuse.a = 1.

            RwD3D9SetRenderState(D3DRS_AMBIENT, 0xffffffff)
            RwD3D9SetRenderState(D3DRS_AMBIENTMATERIALSOURCE, D3DMCS_MATERIAL)

            if flags & rxGEOMETRY_PRELIT:
                # Emmisive color from the vertex colors
                RwD3D9SetRenderState(D3DRS_COLORVERTEX, True)
                RwD3D9SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
            else:
                # Emmisive color from material, set to black
                RwD3D9SetRenderState(D3DRS_COLORVERTEX, False)
                RwD3D9SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)
            LastMaterial.Emissive.r = 0.0
            LastMaterial.Emissive.g = 0.0
            LastMaterial.Emissive.b = 0.0
            LastMaterial.Emissive.a = 1.0

            if surfaceProps.ambient != 1.:
                LastMaterial.Ambient.r =
                surfaceProps.ambient * AmbientSaturated.red
                LastMaterial.Ambient.g =
                surfaceProps.ambient * AmbientSaturated.green
                LastMaterial.Ambient.b =
                surfaceProps.ambient * AmbientSaturated.blue
            else:
                LastMaterial.Ambient.r = AmbientSaturated.red
                LastMaterial.Ambient.g = AmbientSaturated.green
                LastMaterial.Ambient.b = AmbientSaturated.blue
            LastMaterial.Ambient.a = 1.0

        LastMaterial.Specular.r = 0.0
        LastMaterial.Specular.g = 0.0
        LastMaterial.Specular.b = 0.0
        LastMaterial.Specular.a = 1.0

        LastMaterial.Power = 0.0

        hr = DXCHECK(IDirect3DDevice9_SetMaterial(_RwD3DDevice, LastMaterial))

        # #if defined( RWMETRICS )
        _rwD3D9MetricsGet().numMaterialChanges += 1
        # #endif

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# rwDlRenderStateOpen
#
# On entry   :
# On exit    :
void
_rwD3D9RenderStateOpen(void)
    RwInt32 i, dither

    RWFUNCTION(RWSTRING("_rwD3D9RenderStateOpen"))

    D3D9RenderStateCacheClear()
    D3D9TextureStageStateCacheClear()
    D3D9SamplerStageStateCacheClear()
    D3D9ClearCacheMaterials()

    # Fog
    _RwD3D9StateCache.fogEnable = False
    _RwD3D9StateCache.fogType = rwFOGTYPELINEAR
    _RwD3D9StateCache.fogDensity = 1.0
    _RwD3D9StateCache.fogColor = 0

    RwD3D9SetRenderState(D3DRS_FOGENABLE, False)

    if (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_FOGTABLE) != 0 and (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_WFOG) != 0:
        RwD3D9SetRenderState(D3DRS_FOGTABLEMODE, D3DFOG_LINEAR)
        RwD3D9SetRenderState(D3DRS_FOGVERTEXMODE, D3DFOG_NONE)
    else:
        RwD3D9SetRenderState(D3DRS_FOGTABLEMODE, D3DFOG_NONE)
        RwD3D9SetRenderState(D3DRS_FOGVERTEXMODE, D3DFOG_LINEAR)

    RwD3D9SetRenderState(D3DRS_FOGCOLOR, 0)

    # Shading mode
    RwD3D9SetRenderState(D3DRS_SHADEMODE, D3DSHADE_GOURAUD)
    _RwD3D9StateCache.shadeMode = rwSHADEMODEGOURAUD

    # Set Z Compare mode
    RwD3D9SetRenderState(D3DRS_ZFUNC, D3DCMP_LESSEQUAL)
    RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, True)
    RwD3D9SetRenderState(D3DRS_ZENABLE, True)

    _RwD3D9StateCache.zWriteEnable = True
    _RwD3D9StateCache.zTestEnable = True

    # Stencil
    RwD3D9SetRenderState(D3DRS_STENCILENABLE, False)
    RwD3D9SetRenderState(D3DRS_STENCILFAIL, D3DSTENCILOP_KEEP)
    RwD3D9SetRenderState(D3DRS_STENCILZFAIL, D3DSTENCILOP_KEEP)
    RwD3D9SetRenderState(D3DRS_STENCILPASS, D3DSTENCILOP_KEEP)
    RwD3D9SetRenderState(D3DRS_STENCILFUNC, D3DCMP_ALWAYS)
    RwD3D9SetRenderState(D3DRS_STENCILREF, 0)
    RwD3D9SetRenderState(D3DRS_STENCILMASK, 0xFFFFFFFF)
    RwD3D9SetRenderState(D3DRS_STENCILWRITEMASK, 0xFFFFFFFF)

    _RwD3D9StateCache.stencilEnable = False
    _RwD3D9StateCache.stencilFailOp = rwSTENCILOPERATIONKEEP
    _RwD3D9StateCache.stencilZFailOp = rwSTENCILOPERATIONKEEP
    _RwD3D9StateCache.stencilPassOp = rwSTENCILOPERATIONKEEP
    _RwD3D9StateCache.stencilFunction = rwSTENCILFUNCTIONALWAYS
    _RwD3D9StateCache.stencilRef = 0
    _RwD3D9StateCache.stencilMask = 0xFFFFFFFF
    _RwD3D9StateCache.stencilWriteMask = 0xFFFFFFFF

    # Texture stages
    for i in range(0, RWD3D9_MAX_TEXTURE_STAGES):
        # Texture
        DXCHECK(IDirect3DDevice9_SetTexture(_RwD3DDevice, i, None))
        _RwD3D9StateCache.stage[i].curTexRaster = None

        # Texture filter mode - Liner/Trilinear
        if _RwD3D9DeviceCaps.TextureFilterCaps & D3DPTFILTERCAPS_MINFLINEAR:
            RwD3D9SetSamplerState(i, D3DSAMP_MINFILTER, D3DTEXF_LINEAR)
            RwD3D9SetSamplerState(i, D3DSAMP_MAGFILTER, D3DTEXF_LINEAR)
            _RwD3D9StateCache.stage[i].filterMode = rwFILTERLINEAR
        else:
            RwD3D9SetSamplerState(i, D3DSAMP_MINFILTER, D3DTEXF_POINT)
            RwD3D9SetSamplerState(i, D3DSAMP_MAGFILTER, D3DTEXF_POINT)
            _RwD3D9StateCache.stage[i].filterMode = rwFILTERNEAREST

        RwD3D9SetSamplerState(i, D3DSAMP_MIPFILTER, D3DTEXF_NONE)

        # Texture addressing mode
        RwD3D9SetSamplerState(i, D3DSAMP_ADDRESSU, D3DTADDRESS_WRAP)
        RwD3D9SetSamplerState(i, D3DSAMP_ADDRESSV, D3DTADDRESS_WRAP)

        _RwD3D9StateCache.stage[i].texAddressU = rwTEXTUREADDRESSWRAP
        _RwD3D9StateCache.stage[i].texAddressV = rwTEXTUREADDRESSWRAP

        # Border color
        RwD3D9SetSamplerState(i, D3DSAMP_BORDERCOLOR, 0xFF000000)
        _RwD3D9StateCache.stage[i].borderColor = 0xFF000000

        # Max Anisotropy Level: 1 to disable it
        _RwD3D9StateCache.stage[i].maxAnisotropy = 1
        RwD3D9SetSamplerState(i, D3DSAMP_MAXANISOTROPY, 1)

        # Disable stage if not the first one
        if i:
            RwD3D9SetTextureStageState(i, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    # Set default blending modes
    RwD3D9SetRenderState(D3DRS_SRCBLEND, D3DBLEND_SRCALPHA)

    RwD3D9SetRenderState(D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA)

    _RwD3D9StateCache.srcBlend = rwBLENDSRCALPHA
    _RwD3D9StateCache.dstBlend = rwBLENDINVSRCALPHA

    # Set up the alpha compare function for future use
    RwD3D9SetRenderState(D3DRS_ALPHAFUNC, D3DCMP_GREATER)
    _RwD3D9StateCache.alphaTestFunction = rwALPHATESTFUNCTIONGREATER
    _RwD3D9StateCache.alphaTestEnable = True

    RwD3D9SetRenderState(D3DRS_ALPHAREF, 0x00000000)

    # Disable alpha blending
    RwD3D9SetRenderState(D3DRS_ALPHABLENDENABLE, False)
    RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, False)

    _RwD3D9StateCache.vertexAlphaBlendEnable = False
    _RwD3D9StateCache.textureAlphaBlendEnable = False

    # Turn lighting off
    RwD3D9SetRenderState(D3DRS_LIGHTING, False)

    # Cull clockwise facing triangles
    RwD3D9SetRenderState(D3DRS_CULLMODE, D3DCULL_CW)
    _RwD3D9StateCache.cullMode = rwCULLMODECULLBACK

    # Vertex color only until a texture has been set
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    # Diffuse, Specular & Ambient colors come from the material
    RwD3D9SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

    RwD3D9SetRenderState(D3DRS_SPECULARMATERIALSOURCE, D3DMCS_MATERIAL)

    RwD3D9SetRenderState(D3DRS_AMBIENTMATERIALSOURCE, D3DMCS_MATERIAL)

    # Use dithering if possible
    dither = (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_DITHER) ? True : False
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, dither)

    RwD3D9SetRenderState(D3DRS_SPECULARENABLE, False)

    RwD3D9SetRenderState(D3DRS_LOCALVIEWER, False)

    RwD3D9SetRenderState(D3DRS_AMBIENT, 0xffffffff)

    RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)

    _rwD3D9RenderStateFlushCache()

    RWRETURNVOID()

#
# _rwD3D9RenderStateReset
#
# On entry   :
# On exit    :
void
_rwD3D9RenderStateReset(void)
    RwUInt32 fogStart, fogEnd
    alphaRef: "RwUInt32" = None
    RwInt32 i, dither

    RWFUNCTION(RWSTRING("_rwD3D9RenderStateReset"))

    # Save some parameters
    fogStart = RenderStateCache[D3DRS_FOGSTART].value
    fogEnd = RenderStateCache[D3DRS_FOGEND].value

    alphaRef = RenderStateCache[D3DRS_ALPHAREF].value

    # Clear renderstate state
    D3D9RenderStateCacheClear()
    D3D9TextureStageStateCacheClear()
    D3D9SamplerStageStateCacheClear()
    D3D9ClearCacheMaterials()

    # Fog
    RwD3D9SetRenderState(D3DRS_FOGDENSITY, FLOATASDWORD(_RwD3D9StateCache.fogDensity))

    RwD3D9SetRenderState(D3DRS_FOGENABLE, _RwD3D9StateCache.fogEnable)

    if (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_FOGTABLE) != 0 and (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_WFOG) != 0:
        RwD3D9SetRenderState(D3DRS_FOGTABLEMODE, _RwD3D9FogConvTable[_RwD3D9StateCache.fogType])
        RwD3D9SetRenderState(D3DRS_FOGVERTEXMODE, D3DFOG_NONE)
    else:
        RwD3D9SetRenderState(D3DRS_FOGTABLEMODE, D3DFOG_NONE)
        RwD3D9SetRenderState(D3DRS_FOGVERTEXMODE, _RwD3D9FogConvTable[_RwD3D9StateCache.fogType])

    RwD3D9SetRenderState(D3DRS_FOGSTART, fogStart)

    RwD3D9SetRenderState(D3DRS_FOGEND, fogEnd)

    RwD3D9SetRenderState(D3DRS_FOGCOLOR, _RwD3D9StateCache.fogColor)

    # Shading mode
    RwD3D9SetRenderState(D3DRS_SHADEMODE, _RwD3D9ShadeModeConvTable[_RwD3D9StateCache.shadeMode])

    # Set Z Compare mode
    RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, _RwD3D9StateCache.zWriteEnable)

    if _RwD3D9StateCache.zTestEnable:
        RwD3D9SetRenderState(D3DRS_ZFUNC, D3DCMP_LESSEQUAL)
    else:
        RwD3D9SetRenderState(D3DRS_ZFUNC, D3DCMP_ALWAYS)

    if _RwD3D9StateCache.zTestEnable or _RwD3D9StateCache.zWriteEnable:
        RwD3D9SetRenderState(D3DRS_ZENABLE, True)
    else:
        RwD3D9SetRenderState(D3DRS_ZENABLE, False)

    # Stencil
    RwD3D9SetRenderState(D3DRS_STENCILENABLE, _RwD3D9StateCache.stencilEnable)
    RwD3D9SetRenderState(D3DRS_STENCILFAIL, _RwD3D9StencilOpConvTable[_RwD3D9StateCache.stencilFailOp])
    RwD3D9SetRenderState(D3DRS_STENCILZFAIL, _RwD3D9StencilOpConvTable[_RwD3D9StateCache.stencilZFailOp])
    RwD3D9SetRenderState(D3DRS_STENCILPASS, _RwD3D9StencilOpConvTable[_RwD3D9StateCache.stencilPassOp])
    RwD3D9SetRenderState(D3DRS_STENCILFUNC, _RwD3D9CmpFuncConvTable[_RwD3D9StateCache.stencilFunction])
    RwD3D9SetRenderState(D3DRS_STENCILREF, _RwD3D9StateCache.stencilRef)
    RwD3D9SetRenderState(D3DRS_STENCILMASK, _RwD3D9StateCache.stencilMask)
    RwD3D9SetRenderState(D3DRS_STENCILWRITEMASK, _RwD3D9StateCache.stencilWriteMask)

    # Texture states
    for i in range(0, RWD3D9_MAX_TEXTURE_STAGES):
        # Texture
        DXCHECK(IDirect3DDevice9_SetTexture(_RwD3DDevice, i, None))
        _RwD3D9StateCache.stage[i].curTexRaster = None

        # Texture filter mode - Liner/Trilinear
        RwD3D9SetSamplerState(i, D3DSAMP_MINFILTER, _RwD3D9FilterModeConvTable[_RwD3D9StateCache.stage[i].filterMode].minmag)
        RwD3D9SetSamplerState(i, D3DSAMP_MAGFILTER, _RwD3D9FilterModeConvTable[_RwD3D9StateCache.stage[i].filterMode].minmag)
        RwD3D9SetSamplerState(i, D3DSAMP_MIPFILTER, _RwD3D9FilterModeConvTable[_RwD3D9StateCache.stage[i].filterMode].mip)

        # Texture addressing mode
        RwD3D9SetSamplerState(i, D3DSAMP_ADDRESSU, _RwD3D9AddressConvTable[_RwD3D9StateCache.stage[i].texAddressU])

        RwD3D9SetSamplerState(i, D3DSAMP_ADDRESSV, _RwD3D9AddressConvTable[_RwD3D9StateCache.stage[i].texAddressV])

        # Border color
        RwD3D9SetSamplerState(i, D3DSAMP_BORDERCOLOR, _RwD3D9StateCache.stage[i].borderColor)

        # Max Anisotropy Level: 1 to disable it
        RwD3D9SetSamplerState(i, D3DSAMP_MAXANISOTROPY, _RwD3D9StateCache.stage[i].maxAnisotropy)

        # Disable stage if not the first one
        if i:
            RwD3D9SetTextureStageState(i, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    # Set default blending modes
    RwD3D9SetRenderState(D3DRS_SRCBLEND, _RwD3D9BlendConvTable[_RwD3D9StateCache.srcBlend])

    RwD3D9SetRenderState(D3DRS_DESTBLEND, _RwD3D9BlendConvTable[_RwD3D9StateCache.dstBlend])

    # Set up the alpha compare function for future use
    RwD3D9SetRenderState(D3DRS_ALPHAFUNC, _RwD3D9CmpFuncConvTable[_RwD3D9StateCache.alphaTestFunction])
    RwD3D9SetRenderState(D3DRS_ALPHAREF, alphaRef)

    # Disable alpha blending
    if _RwD3D9StateCache.vertexAlphaBlendEnable:
        RwD3D9SetRenderState(D3DRS_ALPHABLENDENABLE, True)
        RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, _RwD3D9StateCache.alphaTestEnable)
    else:
        RwD3D9SetRenderState(D3DRS_ALPHABLENDENABLE, False)
        RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, False)

    _RwD3D9StateCache.textureAlphaBlendEnable = False

    # Turn lighting off
    RwD3D9SetRenderState(D3DRS_LIGHTING, False)

    # Cull clockwise facing triangles
    RwD3D9SetRenderState(D3DRS_CULLMODE, _RwD3D9CullModeConvTable[_RwD3D9StateCache.cullMode])

    # Vertex color only until a texture has been set
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    # Diffuse, Specular & Ambient colors come from the material
    RwD3D9SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

    RwD3D9SetRenderState(D3DRS_SPECULARMATERIALSOURCE, D3DMCS_MATERIAL)

    RwD3D9SetRenderState(D3DRS_AMBIENTMATERIALSOURCE, D3DMCS_MATERIAL)

    # Use dithering if possible
    dither = (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_DITHER) ? True : False
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, dither)

    RwD3D9SetRenderState(D3DRS_SPECULARENABLE, False)

    RwD3D9SetRenderState(D3DRS_LOCALVIEWER, False)

    RwD3D9SetRenderState(D3DRS_AMBIENT, 0xffffffff)

    RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)

    _rwD3D9RenderStateFlushCache()

    RWRETURNVOID()

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Getting Render States
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D9RWGetRenderState
#
# On entry   : Render state to get.
# : Parameter (OUT).
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RWGetRenderState(RwRenderState nState, void *param)
    RWFUNCTION(RWSTRING("_rwD3D9RWGetRenderState"))

    match nState:
        # FOG
        case rwRENDERSTATEFOGENABLE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.fogEnable

            RWRETURN(True)

        case rwRENDERSTATEFOGTYPE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.fogType

            RWRETURN(True)

        case rwRENDERSTATEFOGCOLOR:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.fogColor

            RWRETURN(True)

        case rwRENDERSTATEFOGDENSITY:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.fogDensity

            RWRETURN(True)

        # TEXTURE ADDRESSING

        case rwRENDERSTATETEXTUREADDRESS:
            if _RwD3D9StateCache.stage[0].texAddressU == _RwD3D9StateCache.stage[0].texAddressV:
                # Return our conveniently cached value
                *param = _RwD3D9StateCache.stage[0].texAddressU

                RWRETURN(True)

            # Return and invalid value
            *param = rwTEXTUREADDRESSNATEXTUREADDRESS

            RWRETURN(False)

        case rwRENDERSTATETEXTUREADDRESSU:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stage[0].texAddressU

            RWRETURN(True)

        case rwRENDERSTATETEXTUREADDRESSV:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stage[0].texAddressV

            RWRETURN(True)

        # TEXTURE FILTER MODE

        case rwRENDERSTATETEXTUREFILTER:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stage[0].filterMode

            RWRETURN(True)

        # TEXTURE RASTER

        case rwRENDERSTATETEXTURERASTER:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stage[0].curTexRaster

            RWRETURN(True)

        # Z BUFFER WRITE

        case rwRENDERSTATEZWRITEENABLE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.zWriteEnable

            RWRETURN(True)

        # Z BUFFER TEST

        case rwRENDERSTATEZTESTENABLE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.zTestEnable

            RWRETURN(True)

        # BLENDING MODES

        case rwRENDERSTATESRCBLEND:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.srcBlend

            RWRETURN(True)

        case rwRENDERSTATEDESTBLEND:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.dstBlend

            RWRETURN(True)

        # SHADING MODE

        case rwRENDERSTATESHADEMODE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.shadeMode

            RWRETURN(True)

        # VERTEX ALPHA

        case rwRENDERSTATEVERTEXALPHAENABLE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.vertexAlphaBlendEnable

            RWRETURN(True)

        # BORDER COLOR

        case rwRENDERSTATEBORDERCOLOR:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stage[0].borderColor

            RWRETURN(True)

        # PERSPECTIVELY CORRECT TEXTUREING

        case rwRENDERSTATETEXTUREPERSPECTIVE:
            # Return our conveniently cached value

            RWRETURN(False)

        # CULLING MODE

        case rwRENDERSTATECULLMODE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.cullMode

            RWRETURN(True)

        # STENCIL BUFFER

        case rwRENDERSTATESTENCILENABLE:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilEnable

            RWRETURN(True)

        case rwRENDERSTATESTENCILFAIL:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilFailOp

            RWRETURN(True)

        case rwRENDERSTATESTENCILZFAIL:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilZFailOp

            RWRETURN(True)

        case rwRENDERSTATESTENCILPASS:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilPassOp

            RWRETURN(True)

        case rwRENDERSTATESTENCILFUNCTION:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilFunction

            RWRETURN(True)

        case rwRENDERSTATESTENCILFUNCTIONREF:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilRef

            RWRETURN(True)

        case rwRENDERSTATESTENCILFUNCTIONMASK:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilMask

            RWRETURN(True)

        case rwRENDERSTATESTENCILFUNCTIONWRITEMASK:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.stencilWriteMask

            RWRETURN(True)

        case rwRENDERSTATEALPHATESTFUNCTION:
            # Return our conveniently cached value
            *param = _RwD3D9StateCache.alphaTestFunction

            RWRETURN(True)

        case rwRENDERSTATEALPHATESTFUNCTIONREF:
            # Return our conveniently cached value
            *param = RenderStateCache[D3DRS_ALPHAREF].value

            RWRETURN(True)

        # NOT SUPPORTED

        case _:
            break

    RWRETURN(False)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Setting Render States
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# rwD3D9RenderStateFogEnable
#
# On entry   : A RwBool value defining the desired fog state.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateFogEnable(RwBool fog)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateFogEnable"))

    if fog:
        if not _RwD3D9StateCache.fogEnable:
            if _RwD3D9DeviceCaps.RasterCaps & (D3DPRASTERCAPS_FOGTABLE | D3DPRASTERCAPS_FOGVERTEX):
                FORCE_RENDERSTATE(D3DRS_FOGENABLE, True)
                _RwD3D9StateCache.fogEnable = True
    else:
        if _RwD3D9StateCache.fogEnable:
            FORCE_RENDERSTATE(D3DRS_FOGENABLE, False)
            _RwD3D9StateCache.fogEnable = False

    RWRETURN(True)

#
# rwD3D9RenderStateFogColor
#
# On entry   : A RwUInt32 value defining the desired fog color.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateFogColor(RwUInt32 fogColor)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateFogColor"))

    if fogColor != _RwD3D9StateCache.fogColor:
        FORCE_RENDERSTATE(D3DRS_FOGCOLOR, fogColor)
        _RwD3D9StateCache.fogColor = fogColor

    RWRETURN(True)

#
# rwD3D9RenderStateFogType
#
# On entry   : A RwFogType value defining the desired fog type.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateFogType(RwFogType fogType)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateFogType"))
    RWASSERT(fogType < NUMFOGMODES)
    RWASSERT(fogType >= 0)

    if fogType != _RwD3D9StateCache.fogType:
        if (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_FOGTABLE) != 0 and (_RwD3D9DeviceCaps.RasterCaps & D3DPRASTERCAPS_WFOG) != 0:
            FORCE_RENDERSTATE(D3DRS_FOGTABLEMODE, _RwD3D9FogConvTable[fogType])

            if RenderStateCache[D3DRS_FOGVERTEXMODE].value != D3DFOG_NONE:
                FORCE_RENDERSTATE(D3DRS_FOGVERTEXMODE, D3DFOG_NONE)
        else:
            if RenderStateCache[D3DRS_FOGTABLEMODE].value != D3DFOG_NONE:
                FORCE_RENDERSTATE(D3DRS_FOGTABLEMODE, D3DFOG_NONE)

            FORCE_RENDERSTATE(D3DRS_FOGVERTEXMODE, _RwD3D9FogConvTable[fogType])

        _RwD3D9StateCache.fogType = fogType

    RWRETURN(True)

#
# rwD3D9RenderStateFogDensity
#
# On entry   : A RwReal value defining the desired fog density.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateFogDensity(RwReal fogDensity)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateFogDensity"))

    if fogDensity != _RwD3D9StateCache.fogDensity:
        FORCE_RENDERSTATE(D3DRS_FOGDENSITY, FLOATASDWORD(fogDensity))
        _RwD3D9StateCache.fogDensity = fogDensity

    RWRETURN(True)

#
# _rwD3D9RenderStateTextureAddress
#
# On entry   : A RwTextureAddressMode value defining the desired texture
# addressing mode.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateTextureAddress(RwTextureAddressMode addressMode)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateTextureAddress"))
    RWASSERT(addressMode < NUMADDRESSMODES)
    RWASSERT(addressMode >= 0)

    if addressMode != _RwD3D9StateCache.stage[0].texAddressU:
        _RwD3D9StateCache.stage[0].texAddressU = addressMode

        FORCE_SAMPLERSTATE(0, D3DSAMP_ADDRESSU, _RwD3D9AddressConvTable[addressMode])

    if addressMode != _RwD3D9StateCache.stage[0].texAddressV:
        _RwD3D9StateCache.stage[0].texAddressV = addressMode

        FORCE_SAMPLERSTATE(0, D3DSAMP_ADDRESSV, _RwD3D9AddressConvTable[addressMode])

    RWRETURN(True)

#
# _rwD3D9RenderStateTextureAddressU
#
# On entry   : A RwTextureAddressMode value defining the desired U texture
# addressing mode.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateTextureAddressU(RwTextureAddressMode addressMode)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateTextureAddressU"))
    RWASSERT(addressMode < NUMADDRESSMODES)
    RWASSERT(addressMode >= 0)

    if addressMode != _RwD3D9StateCache.stage[0].texAddressU:
        _RwD3D9StateCache.stage[0].texAddressU = addressMode

        FORCE_SAMPLERSTATE(0, D3DSAMP_ADDRESSU, _RwD3D9AddressConvTable[addressMode])

    RWRETURN(True)

#
# _rwD3D9RenderStateTextureAddressV
#
# On entry   : A RwTextureAddressMode value defining the desired V texture
# addressing mode.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateTextureAddressV(RwTextureAddressMode addressMode)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateTextureAddressV"))
    RWASSERT(addressMode < NUMADDRESSMODES)
    RWASSERT(addressMode >= 0)

    if addressMode != _RwD3D9StateCache.stage[0].texAddressV:
        _RwD3D9StateCache.stage[0].texAddressV = addressMode

        FORCE_SAMPLERSTATE(0, D3DSAMP_ADDRESSV, _RwD3D9AddressConvTable[addressMode])

    RWRETURN(True)

#
# _rwD3D9RenderStateTextureFilter
#
# On entry   : A RwTextureFilterMode value defining the desired filter mode.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateTextureFilter(RwTextureFilterMode filterMode)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateTextureFilter"))
    RWASSERT(filterMode < NUMFILTERMODES)
    RWASSERT(filterMode >= 0)

    if _RwD3D9StateCache.stage[0].maxAnisotropy > 1:
        _RwD3D9StateCache.stage[0].maxAnisotropy = 1

        FORCE_SAMPLERSTATE(0, D3DSAMP_MAXANISOTROPY, 1)

    if filterMode != _RwD3D9StateCache.stage[0].filterMode:
        minmag = _RwD3D9FilterModeConvTable[filterMode].minmag
        mip = _RwD3D9FilterModeConvTable[filterMode].mip

        _RwD3D9StateCache.stage[0].filterMode = filterMode

        FORCE_SAMPLERSTATE(0, D3DSAMP_MINFILTER, minmag)
        FORCE_SAMPLERSTATE(0, D3DSAMP_MAGFILTER, minmag)

        if SamplerStageStateD3D[0][D3DSAMP_MIPFILTER] != mip:
            FORCE_SAMPLERSTATE(0, D3DSAMP_MIPFILTER, mip)

    RWRETURN(True)

#
# _rwD3D9RenderStateSrcBlend
#
# On entry   : A RwBlendFunction value defining the blend state.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateSrcBlend(RwBlendFunction srcBlend)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateSrcBlend"))
    RWASSERT(srcBlend < NUMBLENDMODES)
    RWASSERT(srcBlend >= 0)

    if srcBlend != _RwD3D9StateCache.srcBlend:
        FORCE_RENDERSTATE(D3DRS_SRCBLEND, _RwD3D9BlendConvTable[srcBlend])

        _RwD3D9StateCache.srcBlend = srcBlend

    RWRETURN(True)

#
# _rwD3D9RenderStateDestBlend
#
# On entry   : A RwBlendFunction value defining the blend state.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateDestBlend(RwBlendFunction dstBlend)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateDestBlend"))
    RWASSERT(dstBlend < NUMBLENDMODES)
    RWASSERT(dstBlend >= 0)

    if dstBlend != _RwD3D9StateCache.dstBlend:
        FORCE_RENDERSTATE(D3DRS_DESTBLEND, _RwD3D9BlendConvTable[dstBlend])

        _RwD3D9StateCache.dstBlend = dstBlend

    RWRETURN(True)

#
# _rwD3D9RWSetRasterStage
#
# On entry   : A RwRaster pointer for the desired texture.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RWSetRasterStage(RwRaster *raster, RwUInt32 stage)
    rasExt: "_rwD3D9RasterExt" = None

    RWFUNCTION(RWSTRING("_rwD3D9RWSetRasterStage"))
    RWASSERT(stage < RWD3D9_MAX_TEXTURE_STAGES)

    # #if defined(RWDEBUG)
    if _RwD3D9DeviceCaps.MaxTextureBlendStages <= stage:
        buffer = [None] * 256  # was RwChar[256]

        rwsprintf(buffer, "You are using %d stages. This video card only supports %d stages.", (stage + 1), _RwD3D9DeviceCaps.MaxTextureBlendStages)

        RwDebugSendMessage(rwDEBUGMESSAGE, "_rwD3D9RWSetRasterStage", buffer)

        RWRETURN(False)
    # #endif

    #
    # Check alpha blending
    if raster:
        rasExt = RASTEREXTFROMRASTER(raster)

        RWASSERT(rasExt.texture != None)
    else:
        rasExt = None

    if stage == 0:
        if raster and rasExt.alpha:
            #
            # Enable Alpha Blending if the texture has alpha
            if not _RwD3D9StateCache.textureAlphaBlendEnable:
                _RwD3D9StateCache.textureAlphaBlendEnable = True

                if not _RwD3D9StateCache.vertexAlphaBlendEnable:
                    FORCE_RENDERSTATE(D3DRS_ALPHABLENDENABLE, True)

                    RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, _RwD3D9StateCache.alphaTestEnable)
        else:
            if raster and g_DXT1AlphaChecker:
                if not _RwD3D9StateCache.textureAlphaBlendEnable:
                    _RwD3D9StateCache.textureAlphaBlendEnable = True

                    if not _RwD3D9StateCache.vertexAlphaBlendEnable:
                        FORCE_RENDERSTATE(D3DRS_ALPHABLENDENABLE, True)

                        RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, _RwD3D9StateCache.alphaTestEnable)
            else:
                if _RwD3D9StateCache.textureAlphaBlendEnable:
                    _RwD3D9StateCache.textureAlphaBlendEnable = False

                    #
                    # Disable alpha blending if it has not been explicity set
                    if not _RwD3D9StateCache.vertexAlphaBlendEnable:
                        FORCE_RENDERSTATE(D3DRS_ALPHABLENDENABLE, False)

                        RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, False)

    #
    # Check color
    if raster != _RwD3D9StateCache.stage[stage].curTexRaster:
        _RwD3D9StateCache.stage[stage].curTexRaster = raster

        if raster:
            # Set the texture
            DXCHECK(IDirect3DDevice9_SetTexture(_RwD3DDevice, stage, (rasExt.texture)))

            # Set the palette if it is a palettized texture
            if rasExt.palette:
                DXCHECK(IDirect3DDevice9_SetCurrentTexturePalette(_RwD3DDevice, rasExt.palette.globalindex))

            # #if defined( RWMETRICS )
            RWSRCGLOBAL(metrics).numTextureUploads+=1
            RWSRCGLOBAL(metrics).sizeTextureUploads+=raster.width * raster.height * (raster.depth / 8)
            # #endif
        else:
            DXCHECK(IDirect3DDevice9_SetTexture(_RwD3DDevice, stage, None))

    RWRETURN(True)

#
# _rwD3D9RWGetRasterStage
#
# On exit    : The raster set in the current stage
RwRaster *
_rwD3D9RWGetRasterStage(RwUInt32 stage)
    RWFUNCTION(RWSTRING("_rwD3D9RWGetRasterStage"))
    RWASSERT(stage < RWD3D9_MAX_TEXTURE_STAGES)

    RWRETURN(_RwD3D9StateCache.stage[stage].curTexRaster)

#
# \ingroup rwengined3d9
# \ref RwD3D9SetTextureAnisotropy sets the anisotropic filtering level used
# for every linear mipmapped texture that does not set its own level.
#
# \param level 1 (off), 2, 4, 8 or 16. When textures are set it is clamped
# to what the device supports, so it can be set before the device exists.
void
def RwD3D9SetTextureAnisotropy(level):
    RWAPIFUNCTION(RWSTRING("RwD3D9SetTextureAnisotropy"))

    if level < 1:
        level = 1
    elif level > 16:
        level = 16

    # The next RwD3D9SetTexture of each stage sees a different filter or
    # level than the cached one and sets the sampler states again
    D3D9ForcedAnisotropy = level

    RWRETURNVOID()

#
# \ingroup rwengined3d9
# \ref RwD3D9GetTextureAnisotropy returns the level set with
# \ref RwD3D9SetTextureAnisotropy.
RwUInt32
def RwD3D9GetTextureAnisotropy():
    RWAPIFUNCTION(RWSTRING("RwD3D9GetTextureAnisotropy"))

    RWRETURN(D3D9ForcedAnisotropy)

#
# _rwD3D9SetTextureAnisotropyOffset
#
# Set the anisotropy texture offset that enables the anisotropy plugin
void
_rwD3D9SetTextureAnisotropyOffset(RwInt32 anisotTextureOffset)
    RWFUNCTION(RWSTRING("_rwD3D9SetTextureAnisotropyOffset"))

    RWASSERT(anisotTextureOffset > 0)

    D3D9AnisotTextureOffset = anisotTextureOffset

    RWRETURNVOID()

#
# \ingroup rwengined3d9
# \ref RwD3D9SetTexture assigns a texture to a stage.
#
# This function may change the following texture or sampler states for the
# selected stage, if the states stored in the \ref rwtexture do not match
# those cached in the D3D9 driver:
# \li D3DSAMP_ADDRESSU
# \li D3DSAMP_ADDRESSV
# \li D3DSAMP_MINFILTER
# \li D3DSAMP_MAGFILTER
# \li D3DSAMP_MIPFILTER
# \li D3DSAMP_MAXANISOTROPY
#
#
# \param texture Pointer to an \ref rwtexture, representing the texture
# being set.
# \param stage Stage identifier to which the texture is set. Stage
# identifiers are zero-based. Devices can have up to 8
# textures set, so the maximum value allowed for \e stage is 7.
#
# \return TRUE if the texture value was set, FALSE otherwise.
#
# \see RwD3D9SetSamplerState
# \see RwD3D9GetSamplerStageState
# \see RwD3D9SetTextureStageState
# \see RwD3D9GetTextureStageState
#
RwBool
def RwD3D9SetTexture(texture, stage):
    RWAPIFUNCTION(RWSTRING("RwD3D9SetTexture"))
    RWASSERT(stage < RWD3D9_MAX_TEXTURE_STAGES)

    if texture:
        addressingU: "RwTextureAddressMode" = None
        addressingV: "RwTextureAddressMode" = None
        filtering: "RwTextureFilterMode" = None

        # Addressing mode
        addressingU = RwTextureGetAddressingU(texture)
        if addressingU != _RwD3D9StateCache.stage[stage].texAddressU:
            _RwD3D9StateCache.stage[stage].texAddressU = addressingU

            FORCE_SAMPLERSTATE(stage, D3DSAMP_ADDRESSU, _RwD3D9AddressConvTable[addressingU])

        addressingV = RwTextureGetAddressingV(texture)
        if addressingV != _RwD3D9StateCache.stage[stage].texAddressV:
            _RwD3D9StateCache.stage[stage].texAddressV = addressingV

            FORCE_SAMPLERSTATE(stage, D3DSAMP_ADDRESSV, _RwD3D9AddressConvTable[addressingV])

        # Filter mode
        filtering = RwTextureGetFilterMode(texture)

            anisotropy = 1

            if D3D9AnisotTextureOffset > 0:
                anisotropy = CONSTTEXTUREGETANISOT(texture)

            # The option level only upgrades linear mipmapped filtering;
            # point sampled or unmipmapped textures keep their look
            if anisotropy <= 1 and D3D9ForcedAnisotropy > 1 and _RwD3D9FilterModeConvTable[filtering].minmag == D3DTEXF_LINEAR and _RwD3D9FilterModeConvTable[filtering].mip != D3DTEXF_NONE:
                anisotropy = D3D9ForcedAnisotropy

                # the option can be set before the device exists
                if (_RwD3D9DeviceCaps.TextureFilterCaps & D3DPTFILTERCAPS_MINFANISOTROPIC) == 0:
                    anisotropy = 1
                elif anisotropy > _RwD3D9DeviceCaps.MaxAnisotropy:
                    anisotropy = _RwD3D9DeviceCaps.MaxAnisotropy

            if _RwD3D9StateCache.stage[stage].maxAnisotropy != anisotropy:
                _RwD3D9StateCache.stage[stage].maxAnisotropy = anisotropy

                FORCE_SAMPLERSTATE(stage, D3DSAMP_MAXANISOTROPY, anisotropy)

            if anisotropy > 1:
                filtering += NUMFILTERMODES

        if _RwD3D9StateCache.stage[stage].filterMode != filtering:
            D3DTEXTUREFILTERTYPE minmag, mip

            _RwD3D9StateCache.stage[stage].filterMode = filtering

            minmag = _RwD3D9FilterModeConvTable[filtering].minmag
            mip = _RwD3D9FilterModeConvTable[filtering].mip

            if minmag == D3DTEXF_ANISOTROPIC:
                FORCE_SAMPLERSTATE(stage, D3DSAMP_MINFILTER, D3DTEXF_ANISOTROPIC)
                if _RwD3D9DeviceCaps.TextureFilterCaps & D3DPTFILTERCAPS_MAGFANISOTROPIC:
                    FORCE_SAMPLERSTATE(stage, D3DSAMP_MAGFILTER, D3DTEXF_ANISOTROPIC)
                else:
                    FORCE_SAMPLERSTATE(stage, D3DSAMP_MAGFILTER, D3DTEXF_LINEAR)
            else:
                FORCE_SAMPLERSTATE(stage, D3DSAMP_MINFILTER, minmag)
                FORCE_SAMPLERSTATE(stage, D3DSAMP_MAGFILTER, minmag)

            FORCE_SAMPLERSTATE(stage, D3DSAMP_MIPFILTER, mip)

        # Raster
        _rwD3D9RWSetRasterStage(texture.raster, stage)

        # Check texture parameters
        # #if defined(RWDEBUG)
        if texture.raster != None:
            # Non-pow2 textures only suppor CLAMP
            if addressingU != rwTEXTUREADDRESSCLAMP or addressingV != rwTEXTUREADDRESSCLAMP:
                if texture.raster.width != (1 << _rwD3D9FindMSB(texture.raster.width)) or texture.raster.height != (1 << _rwD3D9FindMSB(texture.raster.height)):
                    buffer = [None] * 256  # was RwChar[256]

                    rwsprintf(buffer, "'%s' has non power of 2 dimensions but is using an addressing mode different than rwTEXTUREADDRESSCLAMP, which is not supported.", texture.name)

                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9SetTexture", buffer)
        # #endif
    else:
        if stage == 0:
            if _RwD3D9StateCache.textureAlphaBlendEnable:
                _RwD3D9StateCache.textureAlphaBlendEnable = False

                #
                # Disable alpha blending if it has not been explicity set
                if not _RwD3D9StateCache.vertexAlphaBlendEnable:
                    FORCE_RENDERSTATE(D3DRS_ALPHABLENDENABLE, False)

                    RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, False)

        if None != _RwD3D9StateCache.stage[stage].curTexRaster:
            _RwD3D9StateCache.stage[stage].curTexRaster = None

            DXCHECK(IDirect3DDevice9_SetTexture(_RwD3DDevice, stage, None))

    RWRETURN(True)

#
# rwD3D9RenderStateZWriteEnable
#
# On entry   : A RwBool value defining the desired Z-write state.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateZWriteEnable(RwBool enable)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateZWriteEnable"))

    if enable:
        if not _RwD3D9StateCache.zWriteEnable:
            if not _RwD3D9StateCache.zTestEnable:
                FORCE_RENDERSTATE(D3DRS_ZENABLE, True)

            FORCE_RENDERSTATE(D3DRS_ZWRITEENABLE, True)

            _RwD3D9StateCache.zWriteEnable = True
    else:
        if _RwD3D9StateCache.zWriteEnable:
            if not _RwD3D9StateCache.zTestEnable:
                FORCE_RENDERSTATE(D3DRS_ZENABLE, False)

            FORCE_RENDERSTATE(D3DRS_ZWRITEENABLE, False)

            _RwD3D9StateCache.zWriteEnable = False
    RWRETURN(True)

#
# rwD3D9RenderStateZTestEnable
#
# On entry   : A RwBool value defining the desired Z-test state.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateZTestEnable(RwBool enable)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateZTestEnable"))

    if enable:
        if not _RwD3D9StateCache.zTestEnable:
            if not _RwD3D9StateCache.zWriteEnable:
                FORCE_RENDERSTATE(D3DRS_ZENABLE, True)

            FORCE_RENDERSTATE(D3DRS_ZFUNC, D3DCMP_LESSEQUAL)

            _RwD3D9StateCache.zTestEnable = True
    else:
        if _RwD3D9StateCache.zTestEnable:
            if not _RwD3D9StateCache.zWriteEnable:
                FORCE_RENDERSTATE(D3DRS_ZENABLE, False)

            FORCE_RENDERSTATE(D3DRS_ZFUNC, D3DCMP_ALWAYS)

            _RwD3D9StateCache.zTestEnable = False

    RWRETURN(True)

#
# rwD3D9RenderStateShadeMode
#
# On entry   : A RwShadeMode value defining the desired shading mode.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateShadeMode(RwShadeMode shadeMode)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateShadeMode"))
    RWASSERT(shadeMode < NUMSHADEMODES)
    RWASSERT(shadeMode >= 0)

    if shadeMode != _RwD3D9StateCache.shadeMode:
        FORCE_RENDERSTATE(D3DRS_SHADEMODE, _RwD3D9ShadeModeConvTable[shadeMode])
        _RwD3D9StateCache.shadeMode = shadeMode

    RWRETURN(True)

#
# _rwD3D9RenderStateVertexAlphaEnable
#
# On entry   : A RwBool value defining the desired vertex alpha state.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateVertexAlphaEnable(RwBool enable)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateVertexAlphaEnable"))

    if enable:
        if not _RwD3D9StateCache.vertexAlphaBlendEnable:
            _RwD3D9StateCache.vertexAlphaBlendEnable = True

            if not _RwD3D9StateCache.textureAlphaBlendEnable:
                FORCE_RENDERSTATE(D3DRS_ALPHABLENDENABLE, True)

                RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, _RwD3D9StateCache.alphaTestEnable)
    else:
        if _RwD3D9StateCache.vertexAlphaBlendEnable:
            _RwD3D9StateCache.vertexAlphaBlendEnable = False

            if not _RwD3D9StateCache.textureAlphaBlendEnable:
                FORCE_RENDERSTATE(D3DRS_ALPHABLENDENABLE, False)

                RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, False)

    RWRETURN(True)

#
# _rwD3D9RenderStateIsVertexAlphaEnable
#
# On exit    : TRUE is vertex alpha blend is enabled.
RwBool
_rwD3D9RenderStateIsVertexAlphaEnable(void)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateIsVertexAlphaEnable"))

    RWRETURN(_RwD3D9StateCache.vertexAlphaBlendEnable)

#
# rwD3D9RenderStateBorderColor
#
# On entry   : A RwInt32 value defining the border color.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateBorderColor(RwUInt32 borderColor)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateBorderColor"))

    if borderColor != _RwD3D9StateCache.stage[0].borderColor:
        _RwD3D9StateCache.stage[0].borderColor = borderColor

        FORCE_SAMPLERSTATE(0, D3DSAMP_BORDERCOLOR, borderColor)

    RWRETURN(True)

#
# rwD3D9RenderStateTexturePerspective
#
# On entry   : A RwBool value defining the perspective texturing state.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateTexturePerspective(RwBool persp)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateTexturePerspective"))

    # Only can set on
    if persp:
        RWRETURN(True)

    # If trying to set off, fail
    RWRETURN(False)

#
# rwD3D9RenderStateCullMode
#
# On entry   : A RwCullMode value defining the culling mode to use.
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
rwD3D9RenderStateCullMode(RwCullMode cullMode)
    RWFUNCTION(RWSTRING("rwD3D9RenderStateCullMode"))
    RWASSERT(cullMode < NUMCULLMODES)
    RWASSERT(cullMode >= 0)

    if cullMode != _RwD3D9StateCache.cullMode:
        FORCE_RENDERSTATE(D3DRS_CULLMODE, _RwD3D9CullModeConvTable[cullMode])

        _RwD3D9StateCache.cullMode = cullMode

    RWRETURN(True)


#
# _rwD3D9RenderStateStencilEnable
#
# On entry   : A RwBool value defining the stencil buffer state.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilEnable(RwBool enable)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilEnable"))

    if enable != _RwD3D9StateCache.stencilEnable:
        FORCE_RENDERSTATE(D3DRS_STENCILENABLE, enable)

        _RwD3D9StateCache.stencilEnable = enable

    RWRETURN(True)

#
# _rwD3D9RenderStateStencilFail
#
# On entry   : A RwStencilOperation value defining the operation to perform if
# the stencil test fails.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilFail(RwStencilOperation operation)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilFail"))
    RWASSERT(operation < NUMSTENCILOPERATIONS)
    RWASSERT(operation >= 0)

    if operation != _RwD3D9StateCache.stencilFailOp:
        FORCE_RENDERSTATE(D3DRS_STENCILFAIL, _RwD3D9StencilOpConvTable[operation])

        _RwD3D9StateCache.stencilFailOp = operation

    RWRETURN(True)

#
# _rwD3D9RenderStateStencilZFail
#
# On entry   : A RwStencilOperation value defining the operation to perform if
# the stencil test passes and the depth test (z-test) fails.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilZFail(RwStencilOperation operation)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilZFail"))
    RWASSERT(operation < NUMSTENCILOPERATIONS)
    RWASSERT(operation >= 0)

    if operation != _RwD3D9StateCache.stencilZFailOp:
        FORCE_RENDERSTATE(D3DRS_STENCILZFAIL, _RwD3D9StencilOpConvTable[operation])

        _RwD3D9StateCache.stencilZFailOp = operation

    RWRETURN(True)

#
# _rwD3D9RenderStateStencilPass
#
# On entry   : A RwStencilOperation value defining the operation to perform if
# both the stencil and the depth (z) tests pass.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilPass(RwStencilOperation operation)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilPass"))
    RWASSERT(operation < NUMSTENCILOPERATIONS)
    RWASSERT(operation >= 0)

    if operation != _RwD3D9StateCache.stencilPassOp:
        FORCE_RENDERSTATE(D3DRS_STENCILPASS, _RwD3D9StencilOpConvTable[operation])

        _RwD3D9StateCache.stencilPassOp = operation

    RWRETURN(True)

#
# _rwD3D9RenderStateStencilFunction
#
# On entry   : A RwStencilFunction value defining the comparison function for
# the stencil test.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilFunction(RwStencilFunction function)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilFunction"))
    RWASSERT(function < NUMCMPFUNCTIONS)
    RWASSERT(function >= 0)

    if function != _RwD3D9StateCache.stencilFunction:
        FORCE_RENDERSTATE(D3DRS_STENCILFUNC, _RwD3D9CmpFuncConvTable[function])

        _RwD3D9StateCache.stencilFunction = function

    RWRETURN(True)

#
# _rwD3D9RenderStateStencilFunctionRef
#
# On entry   : A RwInt32 value defining the reference value for the stencil
# test.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilFunctionRef(RwInt32 ref)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilFunctionRef"))

    if ref != _RwD3D9StateCache.stencilRef:
        FORCE_RENDERSTATE(D3DRS_STENCILREF, ref)

        _RwD3D9StateCache.stencilRef = ref

    RWRETURN(True)

#
# _rwD3D9RenderStateStencilFunctionMask
#
# On entry   : A RwInt32 value defining the mask applied to the reference value
# and each stencil buffer entry to determine the significant bits
# for the stencil test.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilFunctionMask(RwInt32 mask)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilFunctionMask"))

    if mask != _RwD3D9StateCache.stencilMask:
        FORCE_RENDERSTATE(D3DRS_STENCILMASK, mask)

        _RwD3D9StateCache.stencilMask = mask

    RWRETURN(True)

#
# _rwD3D9RenderStateStencilFunctionWriteMask
#
# On entry   : A RwInt32 value defining the write mask applied to values
# written into the stencil buffer.
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RenderStateStencilFunctionWriteMask(RwInt32 writeMask)
    RWFUNCTION(RWSTRING("_rwD3D9RenderStateStencilFunctionWriteMask"))

    if writeMask != _RwD3D9StateCache.stencilWriteMask:
        FORCE_RENDERSTATE(D3DRS_STENCILWRITEMASK, writeMask)

        _RwD3D9StateCache.stencilWriteMask = writeMask

    RWRETURN(True)


#
# _rwD3D9RWSetRenderState
#
# On entry   : Render state to set
# : Parameter
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RWSetRenderState(RwRenderState state, void *param)

    result = False
    uparam: "D3D9UnionParam" = None

    RWFUNCTION(RWSTRING("_rwD3D9RWSetRenderState"))

    #
    # Need to be in a camera update cliche for this to work

    uparam.VoidPtr = param

    match state:
        # FOG

        case rwRENDERSTATEFOGENABLE:
            result = rwD3D9RenderStateFogEnable(uparam.Bool)
        break

        case rwRENDERSTATEFOGCOLOR:
            result = rwD3D9RenderStateFogColor(uparam.UInt32)
        break

        case rwRENDERSTATEFOGTYPE:
            result = rwD3D9RenderStateFogType(uparam.FogType)
        break

        case rwRENDERSTATEFOGDENSITY:
            result = rwD3D9RenderStateFogDensity(*uparam.RealPtr)
        break

        # TEXTURE ADDRESSING

        case rwRENDERSTATETEXTUREADDRESS:
            result = _rwD3D9RenderStateTextureAddress(uparam.TextureAddressMode)
        break

        case rwRENDERSTATETEXTUREADDRESSU:
            result = _rwD3D9RenderStateTextureAddressU(uparam.TextureAddressMode)
        break

        case rwRENDERSTATETEXTUREADDRESSV:
            result = _rwD3D9RenderStateTextureAddressV(uparam.TextureAddressMode)
        break

        # TEXTURE FILTER MODE

        case rwRENDERSTATETEXTUREFILTER:
            result = _rwD3D9RenderStateTextureFilter(uparam.TextureFilterMode)
        break

        # TEXTURE RASTER

        case rwRENDERSTATETEXTURERASTER:
            RWASSERT(uparam.RasterPtr == None or uparam.RasterPtr == RwRasterGetParent(uparam.RasterPtr))
        result = _rwD3D9RWSetRasterStage(uparam.RasterPtr, 0)
        break

        # Z BUFFER WRITE

        case rwRENDERSTATEZWRITEENABLE:
            result = rwD3D9RenderStateZWriteEnable(uparam.Bool)
        break

        # Z BUFFER TEST

        case rwRENDERSTATEZTESTENABLE:
            result = rwD3D9RenderStateZTestEnable(uparam.Bool)
        break

        # BLENDING MODES

        case rwRENDERSTATESRCBLEND:
            result = _rwD3D9RenderStateSrcBlend(uparam.BlendFunction)
        break

        case rwRENDERSTATEDESTBLEND:
            result = _rwD3D9RenderStateDestBlend(uparam.BlendFunction)
        break

        # SHADING MODE

        case rwRENDERSTATESHADEMODE:
            result = rwD3D9RenderStateShadeMode(uparam.ShadeMode)
        break

        # VERTEX ALPHA

        case rwRENDERSTATEVERTEXALPHAENABLE:
            result = _rwD3D9RenderStateVertexAlphaEnable(uparam.Bool)
        break

        # BORDER COLOR

        case rwRENDERSTATEBORDERCOLOR:
            result = rwD3D9RenderStateBorderColor(uparam.UInt32)
        break

        # PERSPECTIVELY CORRECT TEXTUREING

        case rwRENDERSTATETEXTUREPERSPECTIVE:
            result = rwD3D9RenderStateTexturePerspective(uparam.Bool)
        break

        # CULLING MODE

        case rwRENDERSTATECULLMODE:
            result = rwD3D9RenderStateCullMode(uparam.CullMode)
        break

        # STENCIL BUFFER

        case rwRENDERSTATESTENCILENABLE:
            result = _rwD3D9RenderStateStencilEnable(uparam.Bool)
        break

        case rwRENDERSTATESTENCILFAIL:
            result = _rwD3D9RenderStateStencilFail(uparam.StencilOperation)
        break

        case rwRENDERSTATESTENCILZFAIL:
            result = _rwD3D9RenderStateStencilZFail(uparam.StencilOperation)
        break

        case rwRENDERSTATESTENCILPASS:
            result = _rwD3D9RenderStateStencilPass(uparam.StencilOperation)
        break

        case rwRENDERSTATESTENCILFUNCTION:
            result = _rwD3D9RenderStateStencilFunction(uparam.StencilFunction)
        break

        case rwRENDERSTATESTENCILFUNCTIONREF:
            result = _rwD3D9RenderStateStencilFunctionRef(uparam.Int32)
        break

        case rwRENDERSTATESTENCILFUNCTIONMASK:
            result = _rwD3D9RenderStateStencilFunctionMask(uparam.Int32)
        break

        case rwRENDERSTATESTENCILFUNCTIONWRITEMASK:
            result = _rwD3D9RenderStateStencilFunctionWriteMask(uparam.Int32)
        break

        case rwRENDERSTATEALPHATESTFUNCTION:
            if uparam.AlphaTestFunction != _RwD3D9StateCache.alphaTestFunction:
                _RwD3D9StateCache.alphaTestFunction = uparam.AlphaTestFunction

                _RwD3D9StateCache.alphaTestEnable = (uparam.AlphaTestFunction != rwALPHATESTFUNCTIONALWAYS)

                if RenderStateCache[D3DRS_ALPHABLENDENABLE].value:
                    RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, _RwD3D9StateCache.alphaTestEnable)

                FORCE_RENDERSTATE(D3DRS_ALPHAFUNC, _RwD3D9CmpFuncConvTable[uparam.AlphaTestFunction])
        result = True
        break

        case rwRENDERSTATEALPHATESTFUNCTIONREF:
            RwD3D9SetRenderState(D3DRS_ALPHAREF, uparam.UInt32)
        result = True
        break

        # NOT SUPPORTED

        case rwRENDERSTATENARENDERSTATE:
            break

        # #ifdef RW4
        case rwRENDERSTATEUSERSHADERS:
            break
        # #endif

        case rwRENDERSTATEFORCEENUMSIZEINT:
            break

        # #if (0)
        case _:
            result = False
        break
        # #endif /* (0) */

    RWRETURN(result)
