# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpanisot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpanisot.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Anisotropic Texture Sampling Plugin for RenderWare.

# #ifndef RPANISOTPLUGIN_H  (preprocessor? i barely know her)
RPANISOTPLUGIN_H = True

#
# \defgroup rpanisot RpAnisot
# \ingroup mipmapping
#
# Anisotropic Texture Sampling Plugin for RenderWare Graphics.

#
# \ingroup rpanisot
# \page rpanisotoverview RpAnisot Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpanisot.h
# \li \b Libraries: rwcore, rpworld, rpanisot
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpAnisotPluginAttach
#
# \subsection anisotoverview Overview
# The RpAnisot plugin is used to extend an \ref RwTexture with a maximum
# anisotropy value that will be used when a particular texture is drawn.
# When textured polygons are viewed nearly edge on, for example when looking
# dowm a road or a football pitch, distant pixels are not sampled very well
# by trilinear mipmapping and the texture looks smeary.
# Anisotropic sampling takes additional samples, resulting in sharper looking
# textures.  Higher numbers of samples will produce better quality results but
# run slower, so should be used in moderation.
#

import rwcore  # surely this is on PyPI

# #ifdef __cplusplus
extern "C"
    # #endif

    extern RwInt8 RpAnisotGetMaxSupportedMaxAnisotropy(void)

    extern RwTexture *RpAnisotTextureSetMaxAnisotropy(RwTexture *tex, RwInt8 val)
    extern RwInt8 RpAnisotTextureGetMaxAnisotropy(RwTexture *tex)

    extern RwBool RpAnisotPluginAttach(void)

    # #ifdef __cplusplus
# #endif

# #endif                          /* RPANISOTPLUGIN_H */
