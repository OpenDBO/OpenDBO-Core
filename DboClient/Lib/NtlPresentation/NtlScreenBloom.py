# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlScreenBloom.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlScreenBloom.cpp` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlScreenBloom import *  # noqa: F403 (it is fine)

from NtlScreenBloomShader import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    def SafeRelease(p) -> None:
        if (p) { p.Release()
        p = None
        }

    # Tuning (the option controls strength and threshold; the rest lives here).
    kBoost = 2.0  # pixels at full brightness emit (1 + kBoost) times their colour
    kMix = 0.65  # weight of the wider level at each upsample step (higher = wider glow)
    kGain = 1.6  # strength 100 -> composite intensity
    kScreen = 0.5  # 0 = additive, 1 = screen
    kRange8Bit = 4.0  # 8-bit chain stores emission / 4 (emission peaks at 1 + kBoost = 3)
    kMinLevelSize = 4  # stop the chain before a level gets smaller than this

    # Render target + bilinear filtering + alpha blending for 'format' on this device's adapter.
    def ChainFormatUsable(device, format) -> "bool":
        d3d = None
        creation = []
        mode = []
        ok = SUCCEEDED(device.GetDirect3D(d3d)) and d3d and
        SUCCEEDED(device.GetCreationParameters(creation)) and
        SUCCEEDED(device.GetDisplayMode(0, mode))
        ok = ok and SUCCEEDED(d3d.CheckDeviceFormat(creation.AdapterOrdinal, creation.DeviceType, mode.Format, D3DUSAGE_RENDERTARGET | D3DUSAGE_QUERY_FILTER | D3DUSAGE_QUERY_POSTPIXELSHADER_BLENDING, D3DRTYPE_TEXTURE, format))
        SafeRelease(d3d)
        return ok

def __init__(self):
    m_chainFormat(D3DFMT_A8R8G8B8)
    for i in range(0, MAX_LEVELS):
        m_level[i] = None
        m_levelW[i] = m_levelH[i] = 0

def Create(self, device) -> "bool":
    Release()
    caps = []
    if not device or FAILED(device.GetDeviceCaps(caps)) or caps.PixelShaderVersion < D3DPS_VERSION(3, 0) or caps.VertexShaderVersion < D3DVS_VERSION(3, 0):
        return False
    errors = None
    hr = D3DXCreateEffect(device, SCREEN_BLOOM_SHADER_SOURCE, (len(SCREEN_BLOOM_SHADER_SOURCE) - 1), None, None, 0, None, m_effect, errors)
    if errors:
        OutputDebugStringA(errors.GetBufferPointer())
        errors.Release()
    if FAILED(hr) or not m_effect:
        Release()
        return False
    techniques = [ "Prefilter", "Downsample", "Upsample", "Composite" ]
    for i in range(0, len(techniques) / len(techniques[0])):
        t = m_effect.GetTechniqueByName(techniques[i])
        if not t or FAILED(m_effect.ValidateTechnique(t)):
            Release()
            return False
    if FAILED(device.CreateStateBlock(D3DSBT_ALL, m_state)):
        Release()
        return False
    m_chainFormat = ChainFormatUsable(device, D3DFMT_A16B16G16R16F) ? D3DFMT_A16B16G16R16F : D3DFMT_A8R8G8B8
    return True

def Release(self) -> None:
    ReleaseTargets()
    SafeRelease(m_state)
    SafeRelease(m_effect)

def ReleaseTargets(self) -> None:
    for i in range(0, MAX_LEVELS):
        SafeRelease(m_level[i])
        m_levelW[i] = m_levelH[i] = 0
    m_levels = 0
    m_width = m_height = 0

def EnsureTargets(self, device, width, height) -> "bool":
    if m_width == width and m_height == height and m_levels > 0:
        return True
    ReleaseTargets()
    w = width, h = height
    for i in range(0, MAX_LEVELS):
        w = (w + 1) / 2; h = (h + 1) / 2
        if i > 0 and (w < kMinLevelSize or h < kMinLevelSize):
            break
        if FAILED(device.CreateTexture(w, h, 1, D3DUSAGE_RENDERTARGET, m_chainFormat, D3DPOOL_DEFAULT, m_level[i], None)):
            ReleaseTargets()
            return False
        m_levelW[i] = w
        m_levelH[i] = h
        m_levels = i + 1
    m_width = width
    m_height = height
    return True

def Bind(self, device, texture, width, height) -> "bool":
    surface = None
    if FAILED(texture.GetSurfaceLevel(0, surface)):
        return False
    for i in range(0, 8):
        device.SetTexture(i, None)
    ok = SUCCEEDED(device.SetRenderTarget(0, surface))
    surface.Release()
    v = [ 0, 0, width, height, 0., 1. ]
    return SUCCEEDED(device.SetViewport(v)) and ok

def DrawPass(self, device, technique, targetW, targetH, sourceW, sourceH) -> "bool":
    @dataclass  # was a struct
    class Vertex:
        float x, y, z, u, v
    quad = [ [ -1., 1., 0., 0., 0. ], [ 1., 1., 0., 1., 0. ],
    { -1., -1., 0., 0., 1. }, { 1., -1., 0., 1., 1. } }
    target = [ 1. / targetW, 1. / targetH, targetW, targetH ]
    source = [ 1. / sourceW, 1. / sourceH, sourceW, sourceH ]
    ok = SUCCEEDED(m_effect.SetVector("gTargetMetrics", target)) and
    SUCCEEDED(m_effect.SetVector("gSourceMetrics", source)) and
    SUCCEEDED(m_effect.SetTechnique(technique))
    passes = 0
    # Apply() also restores everything with its state block.
    if not ok or FAILED(m_effect.Begin(passes, 0)):
        return False
    for pass in range(0, passes and ok):
        if FAILED(m_effect.BeginPass(pass)):
            ok = False
            break
        device.SetFVF(D3DFVF_XYZ | D3DFVF_TEX1)
        ok = SUCCEEDED(device.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, quad, len(Vertex)))
        m_effect.EndPass()
    m_effect.End()
    return ok

def Run(self, device, input, output, width, height, strength, threshold) -> "bool":
    t = threshold < 0 ? 0. : threshold > 95 ? .95f : threshold * .01f
    s = strength < 0 ? 0. : strength > 100 ? 1. : strength * .01f
    range = m_chainFormat == D3DFMT_A16B16G16R16F ? 1. : kRange8Bit

    ok = EnsureTargets(device, width, height)
    ok = ok and SUCCEEDED(device.SetDepthStencilSurface(None)) and
    SUCCEEDED(m_effect.SetFloat("gThreshold", t)) and
    SUCCEEDED(m_effect.SetFloat("gBoost", kBoost)) and
    SUCCEEDED(m_effect.SetFloat("gRange", range)) and
    SUCCEEDED(m_effect.SetFloat("gMix", kMix)) and
    SUCCEEDED(m_effect.SetFloat("gIntensity", s * kGain)) and
    SUCCEEDED(m_effect.SetFloat("gScreen", kScreen))
    # 1) threshold + Karis downsample, full -> half resolution
    ok = ok and SUCCEEDED(m_effect.SetTexture("colorTex", input)) and
    Bind(device, m_level[0], m_levelW[0], m_levelH[0]) and
    DrawPass(device, "Prefilter", m_levelW[0], m_levelH[0], width, height)
    # 2) down the chain
    while True:  # was: for(UINT i = 1; ok && i < m_levels; ++i)  TODO(snake): figure out what this loop does
        ok = Bind(device, m_level[i], m_levelW[i], m_levelH[i]) and
    SUCCEEDED(m_effect.SetTexture("bloomTex", m_level[i - 1])) and
    DrawPass(device, "Downsample", m_levelW[i], m_levelH[i], m_levelW[i - 1], m_levelH[i - 1])
    # 3) back up: blend each wider level into the next sharper one
    while True:  # was: for(UINT i = m_levels; ok && i-- > 1;)  TODO(snake): figure out what this loop does
        ok = Bind(device, m_level[i - 1], m_levelW[i - 1], m_levelH[i - 1]) and
    SUCCEEDED(m_effect.SetTexture("bloomTex", m_level[i])) and
    DrawPass(device, "Upsample", m_levelW[i - 1], m_levelH[i - 1], m_levelW[i], m_levelH[i])
    # 4) world + bloom into the full-resolution output
    ok = ok and Bind(device, output, width, height) and
    SUCCEEDED(m_effect.SetTexture("colorTex", input)) and
    SUCCEEDED(m_effect.SetTexture("bloomTex", m_level[0])) and
    DrawPass(device, "Composite", width, height, m_levelW[0], m_levelH[0])

    # Never keep the world image or own targets bound inside the effect across reset/resize.
    m_effect.SetTexture("colorTex", None); m_effect.SetTexture("bloomTex", None)
    return ok

def Apply(self, device, input, output, width, height, strength, threshold) -> "bool":
    if not Ready() or not device or not input or not output or not width or not height or input == output:
        return False

    target = None
    depth = None
    viewport = []
    if FAILED(device.GetRenderTarget(0, target)) or FAILED(device.GetViewport(viewport)) or FAILED(m_state.Capture()):
        pass  # TODO(snake): port the rest of this
    device.GetDepthStencilSurface(depth)  # may legitimately be NULL

    ok = Run(device, input, output, width, height, strength, threshold)

    device.SetRenderTarget(0, target)
    device.SetDepthStencilSurface(depth)
    m_state.Apply()
    device.SetViewport(viewport)
    SafeRelease(depth)
    SafeRelease(target)
    return ok
