#ifndef NTL_SMAA_H
#define NTL_SMAA_H

// SMAA 1x (http://www.iryoku.com/smaa/, MIT) as an alternative to the FXAA filter, graphic option SMAA.
// When the option is on and the anti-aliasing setting is FXAA, the world composite runs the three SMAA
// passes (luma edges, blending weights, neighbourhood blending) instead of the FXAA pass. Sharper than
// FXAA: it only touches real edges, so text and fine texture detail stay crisp.
//
// Off by default. Needs vs_3_0 / ps_3_0; when the device lacks them, or anything fails (effect compile,
// lookup textures, targets), Render returns FALSE and the caller draws FXAA as before. The effect is
// compiled at run time from NtlSmaaShader.h on the first use, never while the option is off.

struct RwTexture;

namespace NtlSmaa
{
	// Graphic option (start-up and option apply).
	void SetEnabled(bool enabled);
	bool IsEnabled();

	// Draws 'source' anti-aliased into the bound render target and viewport. Every device state it
	// changes is restored. FALSE: nothing was drawn.
	bool Render(RwTexture* source);

	// Device lost / camera destroy: releases the effect, lookup textures and render targets.
	void Release();
}

#endif
