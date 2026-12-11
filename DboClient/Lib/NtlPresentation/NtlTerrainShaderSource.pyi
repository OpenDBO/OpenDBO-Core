# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlTerrainShaderSource.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlTerrainShaderSource.h` (195 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_TERRAIN_SHADER_SOURCE_H  (preprocessor? i barely know her)
NTL_TERRAIN_SHADER_SOURCE_H = True

# HLSL source of the SM3 terrain shaders, compiled at run time by D3DX (like the FXAA effect),
# so no loose shader file is needed.

static const char TERRAIN_SHADER_SOURCE[] =
"// SM3 terrain: every splat layer of a sector in one pass (NtlTerrainShader.cpp).\n"
"// Reproduces _RpNtlWorldD3D9RenderCallback01 (fixed function, one pass for base + 2 layers and one\n" "// more blended pass per extra layer) and its fixed-function linear fog:\n"
"//   pass colour  = saturate(saturate(saturate(texel * shadow) * vertexColour) - dayNightFactor)\n"
"//   pass 1       = base lerped with layers 0..1 by their alpha maps (BLENDTEXTUREALPHA)\n"
"//   pass 2..4    = layer k, blended over the frame buffer with its alpha map (SRCALPHA / INVSRCALPHA)\n"
"// The passes are composited here with the same \"over\" operator the frame buffer used, so the\n"
"// output (colour, alpha) blended once with SRCALPHA / INVSRCALPHA gives the multi-pass result.\n"
"// Optional improvements are runtime constants and stay exactly neutral at 0.\n"
"// Compiled at run time by D3DX: vs_main (vs_3_0) and ps_main (ps_3_0) once per layer count (LAYERS).\n"
"\n"
"#ifndef LAYERS\n"
"#define LAYERS 5\n"
"#endif\n"
"\n"
"// ---------------------------------------------------------------- vertex shader\n"
"float4x4 gWorldViewProj : register(c0);\n"
"float4x4 gWorldView     : register(c4);\n"
"float4x4 gWorld         : register(c8);\n"
"float4   gUV[22]        : register(c12); // 11 texture transforms (u row, v row) applied to (u, v, 1)\n"
"float4   gShadowUV[2]   : register(c34); // shadow transform rows applied to the camera-space position\n"
"float4   gNormalUV[2]   : register(c36); // object (x, z, 1) -> normal map uv\n"
"\n"
"struct VS_IN\n"
"{\n"
" float4 pos : POSITION
\n"
" float4 color : COLOR0
\n"
" float2 uv : TEXCOORD0
\n"
"}
\n"
"\n"
"struct VS_OUT\n"
"{\n"
" float4 pos : POSITION
\n"
" float4 color : COLOR0
\n"
" float4 t0 : TEXCOORD0
// base, layer 0\n"
" float4 t1 : TEXCOORD1
// layer 1, layer 2\n"
" float4 t2 : TEXCOORD2
// layer 3, layer 4\n"
" float4 t3 : TEXCOORD3
// alpha 0, alpha 1\n"
" float4 t4 : TEXCOORD4
// alpha 2, alpha 3\n"
" float4 t5 : TEXCOORD5
// alpha 4, shadow\n"
" float4 t6 : TEXCOORD6
// camera-space position\n"
" float4 t7 : TEXCOORD7
// world x/z, normal map uv\n"
"}
\n"
"\n"
"float2 Xform(int t, float3 uv1)\n"
"{\n"
"    return float2(dot(uv1, gUV[2 * t].xyz), dot(uv1, gUV[2 * t + 1].xyz));\n"
"}\n"
"\n"
"VS_OUT vs_main(VS_IN i)\n"
"{\n"
" VS_OUT o
\n"
"    float4 p = float4(i.pos.xyz, 1);\n"
"    o.pos = mul(p, gWorldViewProj);\n"
" o.color = i.color
\n"
"    float3 uv1 = float3(i.uv, 1);\n"
"    o.t0 = float4(Xform(0, uv1), Xform(1, uv1));\n"
"    o.t1 = float4(Xform(2, uv1), Xform(3, uv1));\n"
"    o.t2 = float4(Xform(4, uv1), Xform(5, uv1));\n"
"    o.t3 = float4(Xform(6, uv1), Xform(7, uv1));\n"
"    o.t4 = float4(Xform(8, uv1), Xform(9, uv1));\n"
"    float4 view = mul(p, gWorldView);\n"
"    o.t5 = float4(Xform(10, uv1), dot(view, gShadowUV[0]), dot(view, gShadowUV[1]));\n"
"    o.t6 = float4(view.xyz, 1);\n"
"    float4 world = mul(p, gWorld);\n"
"    float3 xz1 = float3(p.x, p.z, 1);\n"
"    o.t7 = float4(world.x, world.z, dot(xz1, gNormalUV[0].xyz), dot(xz1, gNormalUV[1].xyz));\n"
" return o
\n"
"}\n"
"\n"
"// ---------------------------------------------------------------- pixel shader\n"
"// s0..s5 go through RenderWare's own stage cache (RwD3D9SetTexture); s8..s14 are bound directly.\n"
"sampler2D sAlpha0 : register(s0);\n"
"sampler2D sAlpha1 : register(s1);\n"
"sampler2D sAlpha2 : register(s2);\n"
"sampler2D sAlpha3 : register(s3);\n"
"sampler2D sAlpha4 : register(s4);\n"
"sampler2D sShadow : register(s5);\n"
"sampler2D sBase   : register(s8);\n"
"sampler2D sLayer0 : register(s9);\n"
"sampler2D sLayer1 : register(s10);\n"
"sampler2D sLayer2 : register(s11);\n"
"sampler2D sLayer3 : register(s12);\n"
"sampler2D sLayer4 : register(s13);\n"
"sampler2D sNormal : register(s14);\n"
"\n"
"float4 gTFactor  : register(c0); // day/night factor subtracted at the end (D3DTOP_SUBTRACT TFACTOR)\n"
"float4 gFogColor : register(c1); // rgb, w = fog enabled\n"
"float4 gFog      : register(c2); // x start, y end, z 1 / (end - start), w 1 = radial distance (else depth)\n"
"float4 gFlags    : register(c3); // x tile transparency, y baked shadow, z sun shading strength, w macro variation\n"
"float4 gLight    : register(c4); // xyz object-space direction toward the sun, w = N.L of flat ground\n"
"float4 gLimits   : register(c5); // x min shade, y max shade\n"
"\n"
"struct PS_IN\n"
"{\n"
" float4 color : COLOR0
\n"
" float4 t0 : TEXCOORD0
\n"
" float4 t1 : TEXCOORD1
\n"
" float4 t2 : TEXCOORD2
\n"
" float4 t3 : TEXCOORD3
\n"
" float4 t4 : TEXCOORD4
\n"
" float4 t5 : TEXCOORD5
\n"
" float4 t6 : TEXCOORD6
\n"
" float4 t7 : TEXCOORD7
\n"
"}
\n"
"\n"
"float Hash(float2 p)\n"
"{\n"
"    p = frac(p * (1.0 / 289.0)) * 289.0; // keep sin() arguments small far from the origin\n"
"    return frac(sin(dot(p, float2(127.1, 311.7))) * 43758.5453);\n"
"}\n"
"\n"
"float ValueNoise(float2 p)\n"
"{\n"
"    float2 i = floor(p);\n"
"    float2 f = frac(p);\n"
"    f = f * f * (3 - 2 * f);\n"
"    float a = Hash(i), b = Hash(i + float2(1, 0)), c = Hash(i + float2(0, 1)), d = Hash(i + float2(1, 1));\n"
"    return lerp(lerp(a, b, f.x), lerp(c, d, f.x), f.y);\n"
"}\n"
"\n"
"// Fixed-function stage chain after the texture blend: shadow, vertex colour, day/night subtract.\n"
"float3 StageChain(float3 texel, float3 shadow, float3 diffuse)\n"
"{\n"
"    return saturate(saturate(saturate(texel * shadow) * diffuse) - gTFactor.rgb);\n"
"}\n"
"\n"
"void Over(inout float3 premul, inout float alpha, float3 color, float a)\n"
"{\n"
"    premul = color * a + premul * (1 - a);\n"
"    alpha = a + alpha * (1 - a);\n"
"}\n"
"\n"
"float4 ps_main(PS_IN i) : COLOR0\n"
"{\n"
" float4 diffuse = i.color
\n"
" float vertexAlpha = gFlags.x > 0.5 ? diffuse.a : 1
\n"
"    // Samples are unconditional (no gradients inside flow control); unused ones are weighted out.\n"
"    float3 shadow = lerp(1, tex2D(sShadow, i.t5.zw).rgb, gFlags.y);\n"
"\n"
"    // Optional albedo shading: soft sun term and low-frequency macro variation. 1 when both are off.\n"
" float shade = 1
\n"
"    float3 n = normalize(tex2D(sNormal, i.t7.zw).xyz * 2 - 1);\n"
"    shade += gFlags.z * (saturate(dot(n, gLight.xyz)) - gLight.w);\n"
"    [branch] if (gFlags.w > 0)\n"
"    {\n"
"        float m = ValueNoise(i.t7.xy * (1.0 / 43.0)) * 0.65 + ValueNoise(i.t7.xy * (1.0 / 13.7)) * 0.35;\n"
"        shade *= 1 + gFlags.w * (m - 0.5) * 2;\n"
"    }\n"
"    shade = clamp(shade, gLimits.x, gLimits.y);\n"
"\n"
"    // Pass 1: base + layers 0 and 1.\n"
"    float4 c = tex2D(sBase, i.t0.xy);\n"
"#if LAYERS > 0\n"
"    c = lerp(c, tex2D(sLayer0, i.t0.zw), tex2D(sAlpha0, i.t3.xy).a);\n"
"#endif\n"
"#if LAYERS > 1\n"
"    c = lerp(c, tex2D(sLayer1, i.t1.xy), tex2D(sAlpha1, i.t3.zw).a);\n"
"#endif\n"
" float3 premul = 0
\n"
" float alpha = 0
\n"
"    Over(premul, alpha, StageChain(c.rgb * shade, shadow, diffuse.rgb), c.a * vertexAlpha);\n"
"\n"
"    // Passes 2..4: one extra layer each, blended by its alpha map.\n"
"#if LAYERS > 2\n"
"    Over(premul, alpha, StageChain(tex2D(sLayer2, i.t1.zw).rgb * shade, shadow, diffuse.rgb), tex2D(sAlpha2, i.t4.xy).a * vertexAlpha);\n"
"#endif\n"
"#if LAYERS > 3\n"
"    Over(premul, alpha, StageChain(tex2D(sLayer3, i.t2.xy).rgb * shade, shadow, diffuse.rgb), tex2D(sAlpha3, i.t4.zw).a * vertexAlpha);\n"
"#endif\n"
"#if LAYERS > 4\n"
"    Over(premul, alpha, StageChain(tex2D(sLayer4, i.t2.zw).rgb * shade, shadow, diffuse.rgb), tex2D(sAlpha4, i.t5.xy).a * vertexAlpha);\n"
"#endif\n"
"\n"
" float3 color = alpha > 0.0001 ? premul / alpha : premul
\n"
"\n"
"    // Linear fog, same parameters as the fixed-function fog (table/W or vertex: both use the depth).\n"
"    if (gFogColor.w > 0.5)\n"
"    {\n"
"        float d = gFog.w > 0.5 ? length(i.t6.xyz) : i.t6.z;\n"
"        float f = saturate((gFog.y - d) * gFog.z);\n"
"        color = lerp(gFogColor.rgb, color, f);\n"
"    }\n"
"    return float4(color, alpha);\n"
"}\n"

# #endif
