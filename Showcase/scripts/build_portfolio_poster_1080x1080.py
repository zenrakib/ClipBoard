import os
import base64
import subprocess

print("Generating 1080x1080 Apple-Grade Portfolio Poster for ClipBoard...")

# Read AppIcon
with open('AppIcon.png', 'rb') as f:
    app_icon_b64 = 'data:image/png;base64,' + base64.b64encode(f.read()).decode('utf-8')

# Read preview screenshot for the image card inside the UI mockup
sample_img_path = 'docs/screenshots/drag_drop_export.jpg'
if not os.path.exists(sample_img_path):
    sample_img_path = 'docs/screenshots/hero_preview.jpg'
with open(sample_img_path, 'rb') as f:
    sample_img_b64 = 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode('utf-8')

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>ClipBoard for macOS — 1080x1080 Portfolio Poster</title>
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
  }}

  body {{
    width: 1080px;
    height: 1080px;
    overflow: hidden;
    background: #04060A;
    color: #F5F7FA;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Helvetica Neue", sans-serif;
    position: relative;
  }}

  /* Studio Apple Backdrop */
  .canvas {{
    width: 1080px;
    height: 1080px;
    position: relative;
    background:
      radial-gradient(ellipse 90% 55% at 50% -8%, rgba(16, 62, 130, 0.55) 0%, rgba(7, 11, 20, 0.96) 52%, #030407 100%);
    overflow: hidden;
  }}

  /* Subtle precision dot matrix */
  .dot-grid {{
    position: absolute;
    inset: 0;
    background-image: radial-gradient(rgba(255, 255, 255, 0.085) 1px, transparent 1px);
    background-size: 28px 28px;
    mask-image: radial-gradient(circle at 50% 45%, black 35%, transparent 90%);
    -webkit-mask-image: radial-gradient(circle at 50% 45%, black 35%, transparent 90%);
    pointer-events: none;
  }}

  /* Volumetric Glow Orbs */
  .orb {{
    position: absolute;
    border-radius: 50%;
    filter: blur(110px);
    pointer-events: none;
  }}
  .orb-main {{
    width: 680px;
    height: 460px;
    background: radial-gradient(circle, rgba(0, 113, 227, 0.34) 0%, rgba(56, 189, 248, 0.08) 60%, transparent 100%);
    top: 230px;
    left: 50%;
    transform: translateX(-50%);
  }}
  .orb-left {{
    width: 420px;
    height: 420px;
    background: radial-gradient(circle, rgba(56, 189, 248, 0.16) 0%, transparent 70%);
    bottom: -80px;
    left: -60px;
  }}
  .orb-right {{
    width: 420px;
    height: 420px;
    background: radial-gradient(circle, rgba(139, 92, 246, 0.20) 0%, transparent 70%);
    top: 300px;
    right: -80px;
  }}

  /* Outer Safe Padding Container */
  .layout {{
    position: relative;
    z-index: 10;
    width: 1080px;
    height: 1080px;
    padding: 40px 48px 36px 48px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* ============================================= */
  /* 1. TOP HEADER BAR                             */
  /* ============================================= */
  .top-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}

  .brand-lockup {{
    display: flex;
    align-items: center;
    gap: 12px;
    background: rgba(255, 255, 255, 0.055);
    border: 1px solid rgba(255, 255, 255, 0.12);
    padding: 6px 16px 6px 7px;
    border-radius: 999px;
    backdrop-filter: blur(24px);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
  }}
  .brand-icon {{
    width: 34px;
    height: 34px;
    border-radius: 8px;
    box-shadow: 0 3px 12px rgba(0, 113, 227, 0.45);
  }}
  .brand-title {{
    font-size: 16px;
    font-weight: 700;
    letter-spacing: -0.35px;
    color: #FFFFFF;
  }}
  .version-pill {{
    font-size: 11px;
    font-weight: 700;
    color: #38BDF8;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.28);
    padding: 2px 8px;
    border-radius: 999px;
  }}

  .top-badges {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .meta-pill {{
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.11);
    padding: 7px 14px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 600;
    letter-spacing: 0.4px;
    color: rgba(255, 255, 255, 0.85);
    backdrop-filter: blur(20px);
  }}
  .meta-pill.accent {{
    background: rgba(0, 113, 227, 0.16);
    border-color: rgba(56, 189, 248, 0.32);
    color: #7DD3FC;
    text-transform: uppercase;
    letter-spacing: 0.9px;
    font-size: 10.5px;
  }}

  /* ============================================= */
  /* 2. HERO HEADLINE                              */
  /* ============================================= */
  .hero {{
    text-align: center;
    margin-top: 8px;
    margin-bottom: 6px;
  }}
  .hero-eyebrow {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #38BDF8;
    margin-bottom: 10px;
  }}
  .eyebrow-dot {{
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #38BDF8;
    box-shadow: 0 0 10px #38BDF8;
  }}
  .hero-h1 {{
    font-size: 54px;
    font-weight: 800;
    line-height: 1.08;
    letter-spacing: -1.8px;
    color: #FFFFFF;
  }}
  .hero-h1 .line-1 {{
    display: block;
    background: linear-gradient(180deg, #FFFFFF 35%, #CBD5E1 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }}
  .hero-h1 .line-2 {{
    display: block;
    background: linear-gradient(90deg, #38BDF8 0%, #60A5FA 48%, #A78BFA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }}
  .hero-sub {{
    margin-top: 12px;
    font-size: 16.5px;
    font-weight: 400;
    line-height: 1.45;
    color: rgba(255, 255, 255, 0.68);
    max-width: 780px;
    margin-left: auto;
    margin-right: auto;
    letter-spacing: -0.15px;
  }}
  .hero-sub strong {{
    color: #FFFFFF;
    font-weight: 600;
  }}

  /* ============================================= */
  /* 3. MAIN SHOWCASE STAGE (2-COLUMN BENTO)       */
  /* ============================================= */
  .stage {{
    display: grid;
    grid-template-columns: 560px 1fr;
    gap: 22px;
    align-items: stretch;
    margin-top: 8px;
  }}

  /* LEFT: FLOATING MACOS HUD MOCKUP */
  .hud-stage {{
    position: relative;
    display: flex;
    flex-direction: column;
  }}

  .hud-window {{
    width: 100%;
    height: 100%;
    background: linear-gradient(180deg, rgba(25, 30, 42, 0.90) 0%, rgba(16, 19, 28, 0.94) 100%);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 20px;
    backdrop-filter: blur(44px);
    box-shadow:
      0 30px 70px rgba(0, 0, 0, 0.78),
      0 0 0 1px rgba(255, 255, 255, 0.06),
      0 0 55px rgba(0, 113, 227, 0.22),
      inset 0 1px 0 rgba(255, 255, 255, 0.22);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .hud-handle-bar {{
    display: flex;
    justify-content: center;
    padding: 9px 0 4px 0;
  }}
  .hud-handle {{
    width: 44px;
    height: 4px;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.28);
  }}

  .hud-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 4px 18px 9px 18px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.07);
  }}
  .hud-tabs {{
    display: flex;
    align-items: center;
    gap: 18px;
  }}
  .hud-tab {{
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    font-size: 13.5px;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.45);
  }}
  .hud-tab.active {{
    color: #FFFFFF;
  }}
  .hud-tab-dot {{
    width: 4.5px;
    height: 4.5px;
    border-radius: 50%;
    background: #0A84FF;
    box-shadow: 0 0 8px #0A84FF;
  }}
  .hud-header-right {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 11px;
    font-weight: 500;
    color: rgba(255, 255, 255, 0.45);
  }}

  .hud-search {{
    margin: 10px 14px 6px 14px;
    background: rgba(255, 255, 255, 0.055);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 9px;
    padding: 7px 11px;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 12px;
    color: rgba(255, 255, 255, 0.40);
  }}

  .hud-list {{
    flex: 1;
    padding: 6px 14px 14px 14px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
  }}

  .hud-sec-label {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 9.5px;
    font-weight: 700;
    letter-spacing: 0.7px;
    padding: 2px 3px 0 3px;
  }}
  .hud-sec-label.pinned {{ color: #38BDF8; }}
  .hud-sec-label.recent {{ color: rgba(255, 255, 255, 0.42); margin-top: 2px; }}

  .clip-item {{
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 10px;
    display: flex;
    align-items: stretch;
    overflow: hidden;
  }}
  .clip-item.active {{
    background: rgba(255, 255, 255, 0.085);
    border-color: rgba(56, 189, 248, 0.30);
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.30);
  }}
  .clip-accent {{
    width: 3.5px;
    margin: 6px 0 6px 3px;
    border-radius: 3px;
    background: transparent;
  }}
  .clip-item.active .clip-accent {{
    background: #0A84FF;
    box-shadow: 0 0 10px #0A84FF;
  }}

  .clip-body {{
    flex: 1;
    padding: 8px 11px;
    display: flex;
    flex-direction: column;
    gap: 5px;
    min-width: 0;
  }}
  .clip-top-row {{
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 8px;
  }}
  .clip-code {{
    font-family: "SF Mono", Menlo, Consolas, monospace;
    font-size: 11px;
    color: #7DD3FC;
    background: rgba(0, 0, 0, 0.35);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 4px 8px;
    border-radius: 6px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .clip-text {{
    font-size: 12px;
    line-height: 1.38;
    color: rgba(255, 255, 255, 0.90);
  }}
  .clip-meta {{
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 9.5px;
    color: rgba(255, 255, 255, 0.42);
  }}
  .pin-chip {{
    width: 22px;
    height: 22px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .pin-chip.is-pinned {{
    background: rgba(56, 189, 248, 0.16);
    color: #38BDF8;
  }}
  .pin-chip.unpinned {{
    color: rgba(255, 255, 255, 0.25);
  }}

  .clip-img-row {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .clip-thumb {{
    width: 78px;
    height: 48px;
    border-radius: 6px;
    object-fit: cover;
    border: 1px solid rgba(255, 255, 255, 0.16);
  }}
  .dim-pill {{
    background: rgba(255, 255, 255, 0.10);
    color: rgba(255, 255, 255, 0.80);
    font-family: "SF Mono", monospace;
    font-size: 9px;
    padding: 1.5px 5px;
    border-radius: 4px;
  }}

  .hud-footer {{
    padding: 8px 16px;
    background: rgba(0, 0, 0, 0.28);
    border-top: 1px solid rgba(255, 255, 255, 0.06);
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 10px;
    color: rgba(255, 255, 255, 0.45);
  }}

  /* Inline Drag Action Pill inside Image Card */
  .inline-drag-pill {{
    background: linear-gradient(135deg, #0071E3 0%, #38BDF8 100%);
    color: #FFFFFF;
    font-size: 10px;
    font-weight: 700;
    padding: 5px 10px;
    border-radius: 999px;
    box-shadow: 0 4px 14px rgba(0, 113, 227, 0.45);
    display: inline-flex;
    align-items: center;
    gap: 4px;
    align-self: center;
    white-space: nowrap;
    flex-shrink: 0;
  }}

  /* RIGHT: 3 STACKED BENTO FEATURE CARDS */
  .bento-col {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 14px;
  }}

  .bento-card {{
    background: rgba(18, 23, 34, 0.78);
    border: 1px solid rgba(255, 255, 255, 0.11);
    border-radius: 18px;
    padding: 17px 18px;
    backdrop-filter: blur(32px);
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.13);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    position: relative;
    overflow: hidden;
  }}
  .bento-card::before {{
    content: '';
    position: absolute;
    top: 0;
    left: 20px;
    right: 20px;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.32), transparent);
  }}

  .bento-head {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .bento-ico {{
    width: 34px;
    height: 34px;
    border-radius: 9px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
  }}
  .ico-blue {{ background: linear-gradient(135deg, #0071E3, #0EA5E9); }}
  .ico-purple {{ background: linear-gradient(135deg, #7C3AED, #6366F1); }}
  .ico-emerald {{ background: linear-gradient(135deg, #10B981, #059669); }}

  .bento-title {{
    font-size: 15px;
    font-weight: 700;
    letter-spacing: -0.25px;
    color: #FFFFFF;
  }}
  .bento-desc {{
    font-size: 12px;
    line-height: 1.4;
    color: rgba(255, 255, 255, 0.64);
  }}

  /* Keycap + Flow Bar */
  .hotkey-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: rgba(0, 0, 0, 0.38);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 8px 12px;
  }}
  .keys-group {{
    display: flex;
    align-items: center;
    gap: 6px;
  }}
  .keycap {{
    min-width: 32px;
    height: 32px;
    padding: 0 9px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(180deg, #32394A 0%, #1C212E 100%);
    border: 1px solid rgba(255, 255, 255, 0.24);
    border-bottom: 2.5px solid rgba(0, 0, 0, 0.75);
    border-radius: 7px;
    font-size: 13.5px;
    font-weight: 800;
    color: #FFFFFF;
  }}
  .autopaste-pill {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: rgba(16, 185, 129, 0.16);
    border: 1px solid rgba(16, 185, 129, 0.34);
    color: #34D399;
    font-size: 11px;
    font-weight: 700;
    padding: 5px 10px;
    border-radius: 8px;
  }}

  /* Pro Creative Apps Strip */
  .pro-apps-row {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 8px;
    background: rgba(0, 0, 0, 0.38);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 9px 8px;
  }}
  .pro-app {{
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
  }}
  .app-tile {{
    width: 36px;
    height: 36px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13.5px;
    font-weight: 900;
    letter-spacing: -0.4px;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.45);
  }}
  .tile-pr {{ background: #00005B; color: #EA77FF; border: 1.5px solid #EA77FF; }}
  .tile-ae {{ background: #00005B; color: #9999FF; border: 1.5px solid #9999FF; }}
  .tile-dr {{ background: linear-gradient(135deg, #1E1E24, #111116); color: #FF5F56; border: 1.5px solid rgba(255, 95, 86, 0.7); }}
  .tile-ps {{ background: #001E36; color: #31A8FF; border: 1.5px solid #31A8FF; }}
  .tile-fg {{ background: #1E1E22; color: #0ACF83; border: 1.5px solid rgba(10, 207, 131, 0.65); }}
  .app-name {{
    font-size: 9px;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.72);
  }}

  /* Emoji + Privacy Combo Bar */
  .combo-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    background: rgba(0, 0, 0, 0.38);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 8px 12px;
  }}
  .emoji-strip {{
    font-size: 18px;
    display: flex;
    gap: 8px;
  }}
  .shield-tag {{
    font-size: 10.5px;
    font-weight: 700;
    color: #A78BFA;
    background: rgba(139, 92, 246, 0.16);
    border: 1px solid rgba(139, 92, 246, 0.30);
    padding: 4px 9px;
    border-radius: 8px;
    white-space: nowrap;
  }}

  /* ============================================= */
  /* 4. ENGINEERING METRICS / PORTFOLIO SPECS BAR  */
  /* ============================================= */
  .metrics-strip {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    margin-top: 16px;
  }}
  .stat-card {{
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.09);
    border-radius: 14px;
    padding: 13px 16px;
    display: flex;
    flex-direction: column;
    gap: 3px;
    backdrop-filter: blur(20px);
  }}
  .stat-val {{
    font-size: 22px;
    font-weight: 800;
    letter-spacing: -0.6px;
    color: #FFFFFF;
  }}
  .stat-val.green {{ color: #34D399; }}
  .stat-val.blue {{ color: #38BDF8; }}
  .stat-val.purple {{ color: #C084FC; }}
  .stat-val.amber {{ color: #FBBF24; }}
  .stat-lbl {{
    font-size: 11px;
    font-weight: 500;
    color: rgba(255, 255, 255, 0.56);
  }}

  /* ============================================= */
  /* 5. PORTFOLIO FOOTER & CTA                     */
  /* ============================================= */
  .portfolio-footer {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-top: 14px;
    border-top: 1px solid rgba(255, 255, 255, 0.09);
  }}
  .creator-info {{
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .creator-avatar {{
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: linear-gradient(135deg, #0071E3, #6366F1);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    font-weight: 800;
    color: #FFFFFF;
    border: 1.5px solid rgba(255, 255, 255, 0.25);
    box-shadow: 0 4px 14px rgba(0, 113, 227, 0.4);
  }}
  .creator-name {{
    font-size: 14px;
    font-weight: 700;
    color: #FFFFFF;
  }}
  .creator-role {{
    font-size: 11.5px;
    color: rgba(255, 255, 255, 0.55);
    margin-top: 1px;
  }}

  .cta-pill {{
    display: inline-flex;
    align-items: center;
    gap: 9px;
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.18);
    padding: 9px 18px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
    color: #FFFFFF;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
  }}
  .cta-badge {{
    background: #0071E3;
    color: #FFFFFF;
    font-size: 10px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 999px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }}
</style>
</head>
<body>
<div class="canvas">
  <div class="dot-grid"></div>
  <div class="orb orb-main"></div>
  <div class="orb orb-left"></div>
  <div class="orb orb-right"></div>

  <div class="layout">

    <!-- 1. TOP BAR -->
    <div class="top-bar">
      <div class="brand-lockup">
        <img class="brand-icon" src="{app_icon_b64}" alt="ClipBoard" />
        <span class="brand-title">ClipBoard</span>
        <span class="version-pill">v1.0.1</span>
      </div>

      <div class="top-badges">
        <span class="meta-pill">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 6.33c.64-.78 1.08-1.86.96-2.94-.93.04-2.06.62-2.72 1.4-.58.68-1.1 1.78-.96 2.84 1.04.08 2.08-.52 2.72-1.3z"/></svg>
          macOS 13+ · Universal
        </span>
        <span class="meta-pill accent">Portfolio Case Study</span>
      </div>
    </div>

    <!-- 2. HERO TYPOGRAPHY -->
    <div class="hero">
      <div class="hero-eyebrow">
        <span class="eyebrow-dot"></span>
        <span>Native Swift 5.9 · SwiftUI · AppKit</span>
      </div>
      <h1 class="hero-h1">
        <span class="line-1">Win + V Clipboard.</span>
        <span class="line-2">Reimagined for macOS.</span>
      </h1>
      <p class="hero-sub">
        A zero-CPU floating clipboard history & emoji launcher engineered for developers, video editors, and designers — with <strong>1-click auto-paste</strong> & <strong>pro timeline drag-and-drop</strong>.
      </p>
    </div>

    <!-- 3. MAIN SHOWCASE STAGE -->
    <div class="stage">

      <!-- LEFT: ULTRA-CRISP FLOATING APP HUD -->
      <div class="hud-stage">
        <div class="hud-window">
          <div class="hud-handle-bar"><div class="hud-handle"></div></div>

          <div class="hud-header">
            <div class="hud-tabs">
              <div class="hud-tab active">
                <span>Clipboard</span>
                <div class="hud-tab-dot"></div>
              </div>
              <div class="hud-tab">
                <span>Emojis</span>
              </div>
            </div>
            <div class="hud-header-right">
              <span>Pinned: 2</span>
              <span>•</span>
              <span>Clear</span>
            </div>
          </div>

          <div class="hud-search">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
            <span>Search clipboard history, code, or hex...</span>
          </div>

          <div class="hud-list">
            <div class="hud-sec-label pinned">
              <span>PINNED FAVORITES</span>
              <span style="opacity:0.65;">2</span>
            </div>

            <!-- Active Pinned Code Card -->
            <div class="clip-item active">
              <div class="clip-accent"></div>
              <div class="clip-body">
                <div class="clip-top-row">
                  <div class="clip-code">swift build -c release --arch arm64 --arch x86_64</div>
                  <div class="pin-chip is-pinned">
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="currentColor"><path d="M16 12V4h1V2H7v2h1v8l-2 2v2h5.2v6h1.6v-6H18v-2l-2-2z"/></svg>
                  </div>
                </div>
                <div class="clip-meta">
                  <span>Terminal Command</span>
                  <span>•</span>
                  <span>Saved Permanently</span>
                  <span>•</span>
                  <span>10:42 AM</span>
                </div>
              </div>
            </div>

            <!-- Pinned Color Card -->
            <div class="clip-item">
              <div class="clip-accent"></div>
              <div class="clip-body">
                <div class="clip-top-row">
                  <div style="display:flex; align-items:center; gap:8px;">
                    <div style="width:18px; height:18px; border-radius:5px; background:#0071E3; border:1px solid rgba(255,255,255,0.3);"></div>
                    <span class="clip-text" style="font-weight:600;">#0071E3 — Apple Cupertino Accent</span>
                  </div>
                  <div class="pin-chip is-pinned">
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="currentColor"><path d="M16 12V4h1V2H7v2h1v8l-2 2v2h5.2v6h1.6v-6H18v-2l-2-2z"/></svg>
                  </div>
                </div>
                <div class="clip-meta">
                  <span>Design Token</span>
                  <span>•</span>
                  <span>HEX Color</span>
                  <span>•</span>
                  <span>11:15 AM</span>
                </div>
              </div>
            </div>

            <div class="hud-sec-label recent">
              <span>RECENT HISTORY</span>
            </div>

            <!-- Image Card for Pro Drag & Drop -->
            <div class="clip-item" style="background: rgba(0, 113, 227, 0.08); border-color: rgba(56, 189, 248, 0.25);">
              <div class="clip-accent"></div>
              <div class="clip-body">
                <div class="clip-top-row" style="align-items: center;">
                  <div class="clip-img-row">
                    <img class="clip-thumb" src="{sample_img_b64}" alt="Preview" />
                    <div>
                      <div class="clip-text" style="font-weight:600;">Timeline_Graphic_4K.png</div>
                      <div class="clip-meta" style="margin-top:4px;">
                        <span class="dim-pill">1920 × 1080</span>
                        <span>•</span>
                        <span>842 KB PNG</span>
                      </div>
                    </div>
                  </div>
                  <div class="inline-drag-pill">
                    <span>Drag to Timeline</span>
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M5 12h14M13 5l7 7-7 7"/></svg>
                  </div>
                </div>
              </div>
            </div>

            <!-- Text Snippet Card -->
            <div class="clip-item">
              <div class="clip-accent"></div>
              <div class="clip-body">
                <div class="clip-top-row">
                  <div class="clip-text">Built for creators who move fast — copy once, paste or drag anywhere seamlessly.</div>
                  <div class="pin-chip unpinned">
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="currentColor"><path d="M16 12V4h1V2H7v2h1v8l-2 2v2h5.2v6h1.6v-6H18v-2l-2-2z"/></svg>
                  </div>
                </div>
                <div class="clip-meta">
                  <span>Plain Text</span>
                  <span>•</span>
                  <span>81 chars</span>
                  <span>•</span>
                  <span>Just now</span>
                </div>
              </div>
            </div>
          </div>

          <div class="hud-footer">
            <div>
              <span>Click Paste</span>
              <span style="margin:0 5px; opacity:0.4;">•</span>
              <span style="color:#38BDF8; font-weight:600;">Drag to Pro Apps</span>
              <span style="margin:0 5px; opacity:0.4;">•</span>
              <span>Esc Close</span>
            </div>
            <span style="font-weight:600; color:rgba(255,255,255,0.52);">© zenrakib</span>
          </div>
        </div>
      </div>

      <!-- RIGHT: 3 STACKED BENTO CARDS -->
      <div class="bento-col">

        <!-- Bento 1: Global Hotkey & Auto-Paste -->
        <div class="bento-card">
          <div>
            <div class="bento-head">
              <div class="bento-ico ico-blue">
                <svg width="17" height="17" viewBox="0 0 24 24" fill="#FFF"><path d="M13 2L3 14h7l-1 8 10-12h-7l1-8z"/></svg>
              </div>
              <div class="bento-title">Instant Hotkey & Auto-Paste</div>
            </div>
            <div class="bento-desc" style="margin-top:6px;">
              Open anywhere under your cursor. Click any clip to restore focus & synthesize native ⌘V instantly.
            </div>
          </div>
          <div class="hotkey-bar">
            <div class="keys-group">
              <span class="keycap">⌥</span>
              <span style="color:rgba(255,255,255,0.35); font-weight:700;">+</span>
              <span class="keycap">V</span>
            </div>
            <span class="autopaste-pill">✓ 1-Click Auto-Paste</span>
          </div>
        </div>

        <!-- Bento 2: Pro Video & Design Drag-and-Drop -->
        <div class="bento-card">
          <div>
            <div class="bento-head">
              <div class="bento-ico ico-purple">
                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#FFF" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.5" cy="8.5" r="1.5" fill="#FFF"/><path d="m21 15-5-5L5 21"/></svg>
              </div>
              <div class="bento-title">Pro Creative Drag & Drop</div>
            </div>
            <div class="bento-desc" style="margin-top:6px;">
              Drop copied images & assets straight into timelines & layers via native file-URL export.
            </div>
          </div>
          <div class="pro-apps-row">
            <div class="pro-app">
              <div class="app-tile tile-pr">Pr</div>
              <span class="app-name">Premiere</span>
            </div>
            <div class="pro-app">
              <div class="app-tile tile-ae">Ae</div>
              <span class="app-name">After FX</span>
            </div>
            <div class="pro-app">
              <div class="app-tile tile-dr">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="7" r="4" fill="#FF5F56"/><circle cx="7.5" cy="15.5" r="4" fill="#27C93F"/><circle cx="16.5" cy="15.5" r="4" fill="#0A84FF"/></svg>
              </div>
              <span class="app-name">DaVinci</span>
            </div>
            <div class="pro-app">
              <div class="app-tile tile-ps">Ps</div>
              <span class="app-name">Photoshop</span>
            </div>
            <div class="pro-app">
              <div class="app-tile tile-fg">
                <svg width="15" height="18" viewBox="0 0 38 57" fill="none"><path d="M19 28.5a9.5 9.5 0 1 1 19 0 9.5 9.5 0 0 1-19 0Z" fill="#1ABCFE"/><path d="M0 47.5A9.5 9.5 0 0 1 9.5 38H19v9.5a9.5 9.5 0 1 1-19 0Z" fill="#0ACF83"/><path d="M19 0v19h9.5a9.5 9.5 0 1 0 0-19H19Z" fill="#FF7262"/><path d="M0 9.5A9.5 9.5 0 0 0 9.5 19H19V0H9.5A9.5 9.5 0 0 0 0 9.5Z" fill="#F24E1E"/><path d="M0 28.5A9.5 9.5 0 0 0 9.5 38H19V19H9.5A9.5 9.5 0 0 0 0 28.5Z" fill="#A259FF"/></svg>
              </div>
              <span class="app-name">Figma</span>
            </div>
          </div>
        </div>

        <!-- Bento 3: Emoji Search & Privacy Shield -->
        <div class="bento-card">
          <div>
            <div class="bento-head">
              <div class="bento-ico ico-emerald">
                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#FFF" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
              </div>
              <div class="bento-title">Smart Emojis & Privacy Shield</div>
            </div>
            <div class="bento-desc" style="margin-top:6px;">
              Unicode keyword emoji search plus automatic password manager suppression (1Password, Keychain).
            </div>
          </div>
          <div class="combo-row">
            <div class="emoji-strip">
              <span>🔥</span><span>🚀</span><span>⚡️</span><span>✨</span><span>❤️</span>
            </div>
            <span class="shield-tag">100% Local & Safe</span>
          </div>
        </div>

      </div>
    </div>

    <!-- 4. ENGINEERING METRICS BAR -->
    <div class="metrics-strip">
      <div class="stat-card">
        <span class="stat-val green">0.0% CPU</span>
        <span class="stat-lbl">Idle Footprint (ChangeCount Guard)</span>
      </div>
      <div class="stat-card">
        <span class="stat-val blue">1.8 MB</span>
        <span class="stat-lbl">Universal Binary (M1–M4 + Intel)</span>
      </div>
      <div class="stat-card">
        <span class="stat-val purple">15 / 15</span>
        <span class="stat-lbl">Automated Unit Tests Passing</span>
      </div>
      <div class="stat-card">
        <span class="stat-val amber">MIT Open</span>
        <span class="stat-lbl">Free & Open Source on GitHub</span>
      </div>
    </div>

    <!-- 5. PORTFOLIO FOOTER -->
    <div class="portfolio-footer">
      <div class="creator-info">
        <div class="creator-avatar">RH</div>
        <div>
          <div class="creator-name">Designed & Engineered by Rakib Hasan</div>
          <div class="creator-role">@zenrakib · macOS Developer & UI/UX Designer</div>
        </div>
      </div>

      <div class="cta-pill">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.56 0-.28-.01-1.02-.02-2-3.2.7-3.88-1.54-3.88-1.54-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.71 1.26 3.37.96.1-.75.4-1.26.73-1.55-2.56-.29-5.25-1.28-5.25-5.7 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.18 1.18a11.1 11.1 0 0 1 5.79 0c2.21-1.49 3.18-1.18 3.18-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.84 1.19 3.1 0 4.43-2.7 5.41-5.27 5.69.41.36.78 1.07.78 2.15 0 1.55-.01 2.8-.01 3.18 0 .31.21.68.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/></svg>
        <span>github.com/zenrakib/ClipBoard</span>
        <span class="cta-badge">Free Download</span>
      </div>
    </div>

  </div>
</div>
</body>
</html>
"""

html_path = "Showcase/portfolio_poster_1080x1080.html"
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
png_path = "Showcase/ClipBoard_Portfolio_Poster_1080x1080.png"
jpg_path = "Showcase/ClipBoard_Portfolio_Poster_1080x1080.jpg"
abs_html = os.path.abspath(html_path)

# Render crisp 1080x1080 PNG
subprocess.run([
    chrome_path,
    "--headless",
    "--disable-gpu",
    "--hide-scrollbars",
    "--window-size=1080,1080",
    f"--screenshot={png_path}",
    f"file://{abs_html}"
], check=True)

# Convert to high-quality JPG
subprocess.run([
    "ffmpeg", "-y", "-i", png_path, "-q:v", "2", "-frames:v", "1", "-update", "1", jpg_path
], check=True)

# Copy directly to Desktop for instant access
desktop_png = "/Users/rakibhasan/Desktop/ClipBoard-Portfolio-Poster-1080x1080.png"
desktop_jpg = "/Users/rakibhasan/Desktop/ClipBoard-Portfolio-Poster-1080x1080.jpg"
subprocess.run(["cp", png_path, desktop_png], check=True)
subprocess.run(["cp", jpg_path, desktop_jpg], check=True)

print(f"✓ Saved PNG: {png_path} ({os.path.getsize(png_path)} bytes)")
print(f"✓ Saved JPG: {jpg_path} ({os.path.getsize(jpg_path)} bytes)")
print(f"✓ Copied to Desktop: {desktop_png} and {desktop_jpg}")
