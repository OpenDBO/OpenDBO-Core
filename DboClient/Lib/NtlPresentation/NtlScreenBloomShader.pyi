# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlScreenBloomShader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlScreenBloomShader.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_SCREEN_BLOOM_SHADER_H  (preprocessor? i barely know her)
NTL_SCREEN_BLOOM_SHADER_H = True

# HLSL source of the screen bloom effect, compiled at run time by D3DX (like the FXAA effect),
# so no loose shader file is needed.

static const char SCREEN_BLOOM_SHADER_SOURCE[] =
"// Screen bloom (Direct3D 9 effect, fx_2_0 / vs_3_0 / ps_3_0).\n"
"// Runs on the world image before the HUD and the AA composite.\n"
"//   Prefilter  : world (w x h) -> half resolution. 13-tap downsample with a Karis average\n"
"//                (no shimmering from tiny bright particles), then a soft threshold and a\n"
"//                highlight boost (\"how far above white\" is rebuilt from how close a pixel is to white).\n"
"//   Downsample : 13-tap downsample, level i -> level i + 1.\n"
"//   Upsample   : 3x3 tent of level i + 1 blended into level i (SrcAlpha / InvSrcAlpha).\n"
"//   Composite  : world + bloom into a full-resolution target (part additive, part screen).\n"
"\n"
"float4 gTargetMetrics;      // (1/w, 1/h, w, h) of the render target of the current pass\n"
"float4 gSourceMetrics;      // (1/w, 1/h, w, h) of the texture sampled by the current pass\n"
"float  gThreshold;          // brightness where the glow starts (0..1)\n"
"float gBoost
// extra emission of pixels at full brightness\n"
"float  gRange;              // the chain stores emission / gRange (1 on FP16 targets, >1 on 8-bit)\n"
"float  gMix;                // Upsample: weight of the wider (lower) level\n"
"float gIntensity
// Composite: bloom strength\n"
"float gScreen
// Composite: 0 = additive, 1 = screen blend\n"
"\n"
"texture colorTex
\n"
"texture bloomTex
\n"
"\n"
"sampler2D colorTexL
"sampler2D colorTexP
"sampler2D bloomTexL
"\n"
"// Full-screen quad in clip space
D3D9 half-pixel correction applied here.\n"
"void QuadVS(inout float4 position : POSITION, inout float2 texcoord : TEXCOORD0)\n"
"{\n"
"    position = float4(position.xy + float2(-gTargetMetrics.x, gTargetMetrics.y), 0.0, 1.0);\n"
"}\n"
"\n"
"float Luma(float3 c)
"\n"
"// Mostly luminance, with a little of the brightest channel so saturated colours\n"
"// (pure blue has a luminance of 0.07) are not left out, while a blue sky stays below the threshold.\n"
"float Brightness(float3 c)
"\n"
"float3 Tap(sampler2D s, float2 uv)
"\n"
"// 13-tap downsample (Jimenez, \"Next Generation Post Processing in Call of Duty: Advanced Warfare\").\n"
"// o = one source texel. karis = weight each 2x2 group by 1 / (1 + luma) (first pass only).\n"
"float3 Downsample13(sampler2D s, float2 uv, float2 o, bool karis)\n"
"{\n"
"    float3 a = Tap(s, uv + o * float2(-2.0, -2.0));\n"
"    float3 b = Tap(s, uv + o * float2( 0.0, -2.0));\n"
"    float3 c = Tap(s, uv + o * float2( 2.0, -2.0));\n"
"    float3 d = Tap(s, uv + o * float2(-2.0,  0.0));\n"
"    float3 e = Tap(s, uv);\n"
"    float3 f = Tap(s, uv + o * float2( 2.0,  0.0));\n"
"    float3 g = Tap(s, uv + o * float2(-2.0,  2.0));\n"
"    float3 h = Tap(s, uv + o * float2( 0.0,  2.0));\n"
"    float3 i = Tap(s, uv + o * float2( 2.0,  2.0));\n"
"    float3 j = Tap(s, uv + o * float2(-1.0, -1.0));\n"
"    float3 k = Tap(s, uv + o * float2( 1.0, -1.0));\n"
"    float3 l = Tap(s, uv + o * float2(-1.0,  1.0));\n"
"    float3 m = Tap(s, uv + o * float2( 1.0,  1.0));\n"
"    float3 g0 = (j + k + l + m) * 0.25;     // centre box, weight 0.5\n"
"    float3 g1 = (a + b + d + e) * 0.25;     // corner boxes, weight 0.125 each\n"
"    float3 g2 = (b + c + e + f) * 0.25;\n"
"    float3 g3 = (d + e + g + h) * 0.25;\n"
"    float3 g4 = (e + f + h + i) * 0.25;\n"
"    if (karis)\n"
"    {\n"
"        float w0 = 0.5   / (1.0 + Luma(g0));\n"
"        float w1 = 0.125 / (1.0 + Luma(g1));\n"
"        float w2 = 0.125 / (1.0 + Luma(g2));\n"
"        float w3 = 0.125 / (1.0 + Luma(g3));\n"
"        float w4 = 0.125 / (1.0 + Luma(g4));\n"
"        return (g0 * w0 + g1 * w1 + g2 * w2 + g3 * w3 + g4 * w4) / (w0 + w1 + w2 + w3 + w4);\n"
"    }\n"
"    return g0 * 0.5 + (g1 + g2 + g3 + g4) * 0.125;\n"
"}\n"
"\n"
"float4 PrefilterPS(float2 texcoord : TEXCOORD0) : COLOR0\n"
"{\n"
"    float3 c = saturate(Downsample13(colorTexL, texcoord, gSourceMetrics.xy, true));\n"
"    float t = saturate((Brightness(c) - gThreshold) / max(1.0 - gThreshold, 0.001));\n"
"    float w = t * t * (3.0 - 2.0 * t);                  // soft knee\n"
"    return float4(c * (w * (1.0 + gBoost * w)) / gRange, 1.0);\n"
"}\n"
"\n"
"float4 DownsamplePS(float2 texcoord : TEXCOORD0) : COLOR0\n"
"{\n"
"    return float4(Downsample13(bloomTexL, texcoord, gSourceMetrics.xy, false), 1.0);\n"
"}\n"
"\n"
"// 3x3 tent, one source texel apart.\n"
"float3 Tent(sampler2D s, float2 uv, float2 o)\n"
"{\n"
"    float3 c = Tap(s, uv) * 4.0;\n"
"    c += (Tap(s, uv + float2(-o.x, 0.0)) + Tap(s, uv + float2(o.x, 0.0)) +\n" "          Tap(s, uv + float2(0.0, -o.y)) + Tap(s, uv + float2(0.0, o.y))) * 2.0;\n"
"    c += Tap(s, uv + float2(-o.x, -o.y)) + Tap(s, uv + float2(o.x, -o.y)) +\n"
"         Tap(s, uv + float2(-o.x,  o.y)) + Tap(s, uv + float2(o.x,  o.y));\n"
"    return c * (1.0 / 16.0);\n"
"}\n"
"\n"
"float4 UpsamplePS(float2 texcoord : TEXCOORD0) : COLOR0\n"
"{\n"
"    return float4(Tent(bloomTexL, texcoord, gSourceMetrics.xy), gMix);\n"
"}\n"
"\n"
"float4 CompositePS(float2 texcoord : TEXCOORD0, float2 vpos : VPOS) : COLOR0\n"
"{\n"
"    float4 world = tex2Dlod(colorTexP, float4(texcoord, 0.0, 0.0));\n"
"    float3 bloom = Tent(bloomTexL, texcoord, gSourceMetrics.xy) * (gIntensity * gRange);\n"
"    // Tiny ordered dither, only where there is glow: the output is 8-bit and wide gradients band.\n"
"    float dither = frac(dot(vpos, float2(0.75, 0.5)) + 0.25 * frac(vpos.y * 0.5)) - 0.5;\n"
"    bloom = max(bloom + (dither / 255.0) * saturate(Luma(bloom) * 255.0), 0.0);\n"
"    // Between additive (punchy cores) and screen (bright areas such as the sky do not clip to white).\n"
"    float3 base = saturate(world.rgb);\n"
"    float3 c = base + bloom * (1.0 - gScreen * base);\n"
"    return float4(saturate(c), world.a);\n"
"}\n"
"\n"
"#define BLOOM_STATES ZEnable = False
ZWriteEnable = False
AlphaTestEnable = False
CullMode = None
SRGBWriteEnable = False
StencilEnable = False
FogEnable = False
ScissorTestEnable = False
ColorWriteEnable = 15\n"
"\n"
"technique Prefilter { pass P0 { VertexShader = compile vs_3_0 QuadVS(); PixelShader = compile ps_3_0 PrefilterPS();\n"
" AlphaBlendEnable = False
BLOOM_STATES
} }\n"
"technique Downsample { pass P0 { VertexShader = compile vs_3_0 QuadVS(); PixelShader = compile ps_3_0 DownsamplePS();\n"
" AlphaBlendEnable = False
BLOOM_STATES
} }\n"
"technique Upsample { pass P0 { VertexShader = compile vs_3_0 QuadVS(); PixelShader = compile ps_3_0 UpsamplePS();\n"
" AlphaBlendEnable = True
SrcBlend = SrcAlpha
DestBlend = InvSrcAlpha
BlendOp = Add
SeparateAlphaBlendEnable = False
BLOOM_STATES
} }\n"
"technique Composite { pass P0 { VertexShader = compile vs_3_0 QuadVS(); PixelShader = compile ps_3_0 CompositePS();\n"
" AlphaBlendEnable = False
BLOOM_STATES
} }\n"

# #endif
