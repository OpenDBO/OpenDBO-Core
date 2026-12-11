# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlSoftParticlesShader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlSoftParticlesShader.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_SOFT_PARTICLES_SHADER_H  (preprocessor? i barely know her)
NTL_SOFT_PARTICLES_SHADER_H = True

# HLSL source of the soft particles shaders, compiled at run time by D3DX (like the FXAA effect),
# so no loose shader file is needed.

static const char SOFT_PARTICLES_SHADER_SOURCE[] =
"// Soft particles (NtlSoftParticles.cpp, graphic option SOFT_PARTICLES): replaces the\n"
"// fixed-function draw of an effect sprite (particles, beams, hurricanes, lightning, lines) by the same draw\n"
"// through this vs_3_0 / ps_3_0 pair, with the alpha (or the colour, for additive and multiplicative blends)\n"
"// faded by the distance between the sprite and the scene behind it (INTZ depth). The fixed-function setup\n"
"// the C++ side recognised is passed in constants:\n"
"//   vertex  : position * world * view * projection, diffuse (white when the vertex has none), texture\n"
"//             coordinate 0 through the stage 0 texture matrix (identity when disabled).\n"
"//   stage 0 : colour / alpha = op(arg1, arg2) with args among texture, diffuse (= current) and the texture\n"
"//             factor, ops SELECTARG1/2, MODULATE(2X/4X), ADD, ADDSIGNED, SUBTRACT. Stage 1 is disabled.\n"
"//   alpha test (on the authored alpha, before the fade), linear fog (view depth or range), then the fade.\n"
"// The depth test is done here (the INTZ depth cannot be bound while it is sampled): pixels behind the\n"
"// scene are clipped. Blending is the original one, untouched.\n"
"// Compiled at run time by D3DX (entry points vs_main / ps_main, vs_3_0 / ps_3_0).\n"
"\n"
"// ---------------------------------------------------------------- vertex shader\n"
"float4 gWorldViewProj[4] : register(c0);  // columns of world * view * projection\n"
"float4 gWorldView[3]     : register(c4);  // columns x, y, z of world * view (view-space position)\n"
"float4 gTexMatrix[2]     : register(c7);  // texture transform rows, applied to (u, v, 1)\n"
"float4 gVertexFlags      : register(c9);  // x = the vertex has a diffuse colour\n"
"\n"
"struct VS_OUT\n"
"{\n"
" float4 pos : POSITION
\n"
" float4 color : COLOR0
\n"
" float2 uv : TEXCOORD0
\n"
" float4 view : TEXCOORD1
// xyz = view-space position, w = view depth\n"
"}
\n"
"\n"
"VS_OUT vs_main(float4 pos : POSITION, float4 color : COLOR0, float2 uv : TEXCOORD0)\n"
"{\n"
" VS_OUT o
\n"
"    float4 p = float4(pos.xyz, 1.0);\n"
"    o.pos = float4(dot(p, gWorldViewProj[0]), dot(p, gWorldViewProj[1]), dot(p, gWorldViewProj[2]), dot(p, gWorldViewProj[3]));\n"
"    o.color = gVertexFlags.x > 0.5 ? color : float4(1.0, 1.0, 1.0, 1.0);\n"
"    float3 t = float3(uv, 1.0);\n"
"    o.uv = float2(dot(t, gTexMatrix[0].xyz), dot(t, gTexMatrix[1].xyz));\n"
"    float3 v = float3(dot(p, gWorldView[0]), dot(p, gWorldView[1]), dot(p, gWorldView[2]));\n"
"    o.view = float4(v, v.z);\n"
" return o
\n"
"}\n"
"\n"
"// ---------------------------------------------------------------- pixel shader\n"
"sampler2D sBase  : register(s0);  // stage 0 texture with its own sampler states\n"
"sampler2D sScene : register(s15); // INTZ scene depth, point sampled\n"
"\n"
"float4 gColorArg1 : register(c0);  // weights of texture, diffuse, texture factor\n"
"float4 gColorArg2 : register(c1);\n"
"float4 gColorOp   : register(c2);  // arg1, arg2, arg1 * arg2, bias\n"
"float4 gAlphaArg1 : register(c3);\n"
"float4 gAlphaArg2 : register(c4);\n"
"float4 gAlphaOp   : register(c5);\n"
"float4 gScale     : register(c6);  // colour scale, alpha scale, 1 = a texture is bound, 0\n"
"float4 gTFactor   : register(c7);  // D3DRS_TEXTUREFACTOR\n"
"float4 gSoft      : register(c8);  // colour fade weight, alpha fade weight, neutral colour, 1 / range\n"
"float4 gDepth     : register(c9);  // 1 / depth width, 1 / depth height, projection _43, projection _33\n"
"float4 gFogColor  : register(c10); // rgb, a = fog enabled\n"
"float4 gFog       : register(c11); // end, 1 / (end - start), 1 = by distance (else view depth), 0\n"
"float4 gAlphaTest : register(c12); // x = enabled, y = threshold\n"
"\n"
"struct PS_IN\n"
"{\n"
" float4 color : COLOR0
\n"
" float2 uv : TEXCOORD0
\n"
" float4 view : TEXCOORD1
\n"
" float2 vpos : VPOS
\n"
"}
\n"
"\n"
"float4 ps_main(PS_IN i) : COLOR0\n"
"{\n"
" // Scene depth behind self pixel . view depth
the hardware depth test, done by hand.\n"
"    float d = tex2Dlod(sScene, float4((i.vpos + 0.5) * gDepth.xy, 0.0, 0.0)).r;\n"
"    float zs = gDepth.z / min(d - gDepth.w, -1e-6);\n"
" float zp = i.view.w
\n"
"    clip(zs - zp);\n"
"\n"
"    // Stage 0 of the fixed-function pipeline as it was set up for the original draw.\n"
"    float4 tex = lerp(float4(1.0, 1.0, 1.0, 1.0), tex2D(sBase, i.uv), gScale.z);\n"
" float4 dif = i.color
\n"
" float3 c1 = gColorArg1.x * tex.rgb + gColorArg1.y * dif.rgb + gColorArg1.z * gTFactor.rgb
\n"
" float3 c2 = gColorArg2.x * tex.rgb + gColorArg2.y * dif.rgb + gColorArg2.z * gTFactor.rgb
\n"
" float a1 = gAlphaArg1.x * tex.a + gAlphaArg1.y * dif.a + gAlphaArg1.z * gTFactor.a
\n"
" float a2 = gAlphaArg2.x * tex.a + gAlphaArg2.y * dif.a + gAlphaArg2.z * gTFactor.a
\n"
"    float3 rgb = saturate((gColorOp.x * c1 + gColorOp.y * c2 + gColorOp.z * c1 * c2 + gColorOp.w) * gScale.x);\n"
"    float a = saturate((gAlphaOp.x * a1 + gAlphaOp.y * a2 + gAlphaOp.z * a1 * a2 + gAlphaOp.w) * gScale.y);\n"
"\n"
"    // Alpha test on the authored alpha (the hardware test is off during this draw).\n"
"    clip(gAlphaTest.x > 0.5 ? a - gAlphaTest.y : 1.0);\n"
"\n"
"    // Linear fog with the fixed-function parameters.\n"
"    if (gFogColor.a > 0.5)\n"
"    {\n"
"        float dist = gFog.z > 0.5 ? length(i.view.xyz) : zp;\n"
"        rgb = lerp(gFogColor.rgb, rgb, saturate((gFog.x - dist) * gFog.y));\n"
"    }\n"
"\n"
"    // Soft contact: fade toward what the blend leaves unchanged (alpha 0, black for additive, white for multiply).\n"
"    float fade = saturate((zs - zp) * gSoft.w);\n"
"    rgb = lerp(gSoft.zzz, rgb, lerp(1.0, fade, gSoft.x));\n"
"    a *= lerp(1.0, fade, gSoft.y);\n"
"    return float4(rgb, a);\n"
"}\n"

# #endif
