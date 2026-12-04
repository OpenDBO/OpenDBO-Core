// --------------------------------------------------------------------------------------
// SkillCustomizeViewer layout. The surfaces come from GuiDevTool's GuiDevTest.srf/.rsr.
// Type a skill script path in ibxBuild (empty: sample.txt) and press Build or Enter.

dialog dlgMain
{
	x	= 0;
	y	= 0;
	width	= 1024;
	height	= 768;

	surface_file = "GuiDevTest.srf";

	inputbox ibxBuild
	{
		x		= 10;
		y		= 14;
		width		= 200;
		height		= 20;

		font_height	= 120;
		maxlength	= 250;
		readonly	= false;

		text_color_red		= 255;
		text_color_green	= 255;
		text_color_blue		= 255;

		surface_file	= "GuiDevTest.srf";
		surface		= "srfChat";
	}

	button btnBuild
	{
		x		= 220;
		y		= 13;
		width		= 99;
		height		= 22;

		text		= "Build";
		text_style	= center;
		textcolor_up_red	= 0;
		textcolor_up_green	= 0;
		textcolor_up_blue	= 0;
		textcolor_focus_red	= 0;
		textcolor_focus_green	= 0;
		textcolor_focus_blue	= 160;
		textcolor_down_red	= 0;
		textcolor_down_green	= 0;
		textcolor_down_blue	= 0;

		surface_file	= "GuiDevTest.srf";
		surface_up	= "combo";
		surface_down	= "combo";
		surface_focus	= "combo";
		surface_disable	= "combo";
	}

	button btnActive
	{
		x		= 325;
		y		= 13;
		width		= 99;
		height		= 22;

		text		= "Activate";
		text_style	= center;
		textcolor_up_red	= 0;
		textcolor_up_green	= 0;
		textcolor_up_blue	= 0;
		textcolor_focus_red	= 0;
		textcolor_focus_green	= 0;
		textcolor_focus_blue	= 160;
		textcolor_down_red	= 0;
		textcolor_down_green	= 0;
		textcolor_down_blue	= 0;

		surface_file	= "GuiDevTest.srf";
		surface_up	= "combo";
		surface_down	= "combo";
		surface_focus	= "combo";
		surface_disable	= "combo";
	}

	dialog dlgView
	{
		x		= 10;
		y		= 48;
		width		= 700;
		height		= 710;
		clipping	= true;

		dialog dlgCustomize
		{
			x		= 0;
			y		= 0;
			width		= 700;
			height		= 710;
			clipping	= true;
		}
	}

	scrollbar scbScroll
	{
		x		= 712;
		y		= 48;
		width		= 12;
		height		= 710;

		button_height	= 19;
		button_width	= 12;
		slider_height	= 39;
		slider_width	= 12;

		surface_file	= "GuiDevTest.srf";

		increase_surface_up		= "srfScrollNextBtnUp";
		increase_surface_down		= "srfScrollNextBtnDown";
		increase_surface_focus		= "srfScrollNextBtnFoc";
		increase_surface_disable	= "srfScrollNextBtnDown";
		decrease_surface_up		= "srfScrollPrevBtnUp";
		decrease_surface_down		= "srfScrollPrevBtnDown";
		decrease_surface_focus		= "srfScrollPrevBtnFoc";
		decrease_surface_disable	= "srfScrollPrevBtnDown";
		slider_surface			= "srfScrollMedium";
		layout_surface			= "srfScrollLayout";
	}

	staticbox stbError
	{
		x		= 735;
		y		= 48;
		width		= 280;
		height		= 710;

		text_style	= left;
		text_color_red		= 255;
		text_color_green	= 255;
		text_color_blue		= 255;
	}
}
