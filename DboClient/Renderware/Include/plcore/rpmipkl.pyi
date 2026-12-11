# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rpmipkl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rpmipkl.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# PS2 Mipmap K&L plugin for Renderware.

# #ifndef RPMIPMAPKLPLUGIN_H  (preprocessor? i barely know her)
RPMIPMAPKLPLUGIN_H = True

#
# \defgroup rpmipkl RpMipmapKL
# \ingroup mipmapping
#
# PlayStation 2 / MipMap KL Value Plugin for RenderWare Graphics.

import rwcore  # surely this is on PyPI

# #ifdef __cplusplus
extern "C"
    # #endif

    # #if (defined(SKY2_DRVMODEL_H)) || (defined(NULLSKY_DRVMODEL_H))

    RpMipmapKLTextureSetDefaultK = RpSkyTextureSetDefaultMipmapK

    RpMipmapKLTextureSetDefaultL = RpSkyTextureSetDefaultMipmapL

    RpMipmapKLTextureGetDefaultK = RpSkyTextureGetDefaultMipmapK

    RpMipmapKLTextureGetDefaultL = RpSkyTextureGetDefaultMipmapL

    RpMipmapKLTextureSetK = RpSkyTextureSetMipmapK

    RpMipmapKLTextureSetL = RpSkyTextureSetMipmapL

    RpMipmapKLTextureGetK = RpSkyTextureGetMipmapK

    RpMipmapKLTextureGetL = RpSkyTextureGetMipmapL

    RpMipmapKLPluginAttach = lambda : (True)

    # #else /*  (defined(SKY2_DRVMODEL_H)) || (defined(NULLSKY_DRVMODEL_H)) */

    extern RwReal RpMipmapKLTextureSetDefaultK(RwReal val)
    extern RwUInt32 RpMipmapKLTextureSetDefaultL(RwUInt32 val)
    extern RwReal RpMipmapKLTextureGetDefaultK(void)
    extern RwUInt32 RpMipmapKLTextureGetDefaultL(void)

    extern RwTexture *RpMipmapKLTextureSetK(RwTexture *tex, RwReal val)
    extern RwTexture *RpMipmapKLTextureSetL(RwTexture *tex, RwUInt32 val)
    extern RwReal RpMipmapKLTextureGetK(RwTexture *tex)
    extern RwUInt32 RpMipmapKLTextureGetL(RwTexture *tex)

    extern RwBool RpMipmapKLPluginAttach(void)

    # #endif /*  (defined(SKY2_DRVMODEL_H)) || (defined(NULLSKY_DRVMODEL_H)) */

    # #ifdef __cplusplus
# #endif

# #endif                          /* RPMIPMAPKLPLUGIN_H */
