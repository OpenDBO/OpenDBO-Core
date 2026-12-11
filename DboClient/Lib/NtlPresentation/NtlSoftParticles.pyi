# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlSoftParticles.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlSoftParticles.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_SOFT_PARTICLES_H  (preprocessor? i barely know her)
NTL_SOFT_PARTICLES_H = True

# Soft particles (graphic option SOFT_PARTICLES, off by default; SOFT_PARTICLE_RANGE in cm):
# effect sprites fade out where they meet the ground and the walls instead of being cut by a
# hard line, using the INTZ world depth of the RW D3D9 driver.
#
# Every effect draw, including those of the RenderWare plugins (rpptank / rpprtstd) and the
# release draw macros, flushes RenderWare's render states first; while one effect component is
# rendered (BeginEffect / EndEffect) the driver's pre-draw hook (_rwD3D9PreDrawHook) runs there.
# With the option off the hook is never installed.
# Inside, a draw whose fixed-function setup is recognised (FVF or declaration with position +
# diffuse + uv, no vertex or pixel shader, lighting off, stage 0 colour / alpha ops among
# SELECTARG / MODULATE / ADD / SUBTRACT on texture / diffuse / texture factor, stage 1 disabled,
# depth test on and depth write off, SRCALPHA / INVSRCALPHA, SRCALPHA / ONE, ONE / ONE,
# ONE / INVSRCALPHA, ONE / INVSRCCOLOR or a multiplicative blend, linear fog) is drawn once
# through the ps_3_0 path with the depth unbound and the depth test done in the shader; anything
# else is drawn unchanged. The depth stays unbound across consecutive soft draws of a component.
#
# Never without INTZ, without shader model 3, outside the world camera, when the world camera
# does not render with the INTZ world depth (MSAA mode, SSAA 2x), or for decals, meshes, post
# effects, traces and weapon upgrade glows (they lie on a surface on purpose).
class NtlSoftParticles:  # namespace (namespaces are just classes if you squint)
    # Graphic options (start-up and option apply). rangeCm: depth over which a sprite fades in
    # in front of the scene, 5..400 centimetres.
    def SetOptions(enabled, rangeCm) -> None: ...

    # Every frame outside the camera update (CNtlPostEffectCamera::PostCameraBeginUpdate): asks
    # for the sampleable depth when the option is on, gives it back when it is off.
    def BeginFrame() -> None: ...

    # Around the render of one effect component (CNtlInstanceEffect::Render). BeginEffect returns
    # false (and EndEffect must not be called) when the component is drawn the original way.
    def BeginEffect(systemType) -> "bool": ...
    def EndEffect() -> None: ...

    # Before every device Reset and on shutdown.
    def Release() -> None: ...

# #endif
