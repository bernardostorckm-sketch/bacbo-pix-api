<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Metodo sevenn — Robo mines Sevenn</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;800;900&family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />
  <style>
    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Inter', sans-serif;
    }

    body {
      background:
        radial-gradient(circle at 50% 0%, rgba(210, 22, 34, 0.3) 0%, transparent 56%),
        radial-gradient(circle at 85% 22%, rgba(153, 14, 24, 0.18) 0%, transparent 48%),
        linear-gradient(180deg, #0b0708 0%, #060506 60%, #040405 100%);
      color: #ffffff;
      min-height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 24px 14px;
      overflow-x: hidden;
    }

    .stage-wrapper {
      width: 100%;
      max-width: 860px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 20px;
    }

    @media (min-width: 760px) {
      .stage-wrapper.with-bubbles {
        flex-direction: row;
        align-items: center;
        gap: 34px;
      }
    }

    .app-container {
      width: 100%;
      max-width: 430px;
      display: flex;
      flex-direction: column;
      gap: 15px;
      flex-shrink: 0;
    }

    .screen {
      display: none;
      flex-direction: column;
      gap: 15px;
      animation: luxuryFade 0.32s ease;
    }

    .screen.active {
      display: flex;
    }

    @keyframes luxuryFade {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Topo Discreto */
    .top-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
    }

    .top-actions {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .badge-online {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(255, 255, 255, 0.02);
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.8px;
      color: #f4f4f5;
      text-transform: uppercase;
      box-shadow: inset 0 1px 0 rgba(255, 75, 85, 0.18);
    }

    .dot-online {
      width: 8px;
      height: 8px;
      background-color: #ff2a34;
      border-radius: 50%;
      box-shadow: 0 0 10px #ff2a34;
      animation: pulse 1.6s infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.45; transform: scale(0.85); }
    }

    .badge-vip,
    .btn-back {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(255, 255, 255, 0.025);
      border: none;
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.7px;
      color: #ff8a90;
      cursor: pointer;
      box-shadow: inset 0 1px 0 rgba(255, 90, 100, 0.24);
      transition: transform 0.15s ease, filter 0.15s ease;
    }

    .btn-back:hover {
      filter: brightness(1.18);
    }

    /* Título de Luxo em Vermelho e Preto */
    .luxury-title {
      text-align: center;
      font-family: 'Cinzel', 'Inter', sans-serif;
      font-size: 30px;
      font-weight: 900;
      letter-spacing: 0.5px;
      background: linear-gradient(180deg, #ffffff 0%, #ff6b72 48%, #990b14 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      filter: drop-shadow(0 6px 22px rgba(220, 20, 35, 0.34));
    }

    .luxury-sub {
      text-align: center;
      font-size: 12.5px;
      font-weight: 600;
      color: #d4d4d8;
      line-height: 1.55;
    }

    /* Card de Entrada Luxuoso */
    .lobby-card {
      background:
        radial-gradient(circle at 50% 0%, rgba(190, 18, 28, 0.16) 0%, transparent 65%),
        linear-gradient(165deg, rgba(255, 255, 255, 0.03) 0%, rgba(10, 6, 7, 0.85) 100%);
      border-radius: 22px;
      padding: 24px 18px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 14px;
      box-shadow:
        0 18px 40px rgba(0, 0, 0, 0.78),
        inset 0 1px 0 rgba(255, 90, 100, 0.2);
    }

    .crown-emblem {
      width: 72px;
      height: 72px;
      border-radius: 22px;
      background: linear-gradient(145deg, rgba(34, 24, 26, 0.92), rgba(14, 10, 11, 0.96));
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow:
        0 12px 26px rgba(0, 0, 0, 0.75),
        0 0 22px rgba(255, 190, 50, 0.16),
        inset 0 1px 0 rgba(255, 240, 180, 0.32);
    }

    /* Área Clicável dos Diamantes + Clique Aqui com Seta */
    .diamonds-trigger-area {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
      padding-top: 2px;
    }

    .click-hint {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.9px;
      text-transform: uppercase;
      color: #ff9aa0;
      background: rgba(185, 20, 30, 0.22);
      padding: 5px 12px;
      border-radius: 999px;
      box-shadow:
        0 0 14px rgba(220, 28, 42, 0.28),
        inset 0 1px 0 rgba(255, 190, 195, 0.28);
      animation: bounceArrow 1.3s ease-in-out infinite;
    }

    .arrow-down {
      display: inline-block;
      font-size: 13px;
      color: #ff4d57;
    }

    @keyframes bounceArrow {
      0%, 100% { transform: translateY(0); }
      50% { transform: translateY(-4px); }
    }

    .preview-row {
      display: flex;
      justify-content: center;
      gap: 12px;
      padding: 2px 0;
    }

    .preview-tile {
      width: 56px;
      height: 56px;
      border: none;
      cursor: pointer;
      border-radius: 12px;
      background: linear-gradient(155deg, #2a1216 0%, #14090b 55%, #090506 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow:
        -4px -4px 0px #050304,
        -6px -6px 10px rgba(0, 0, 0, 0.88),
        0 0 16px rgba(56, 189, 248, 0.24),
        inset 0 1px 0 rgba(255, 130, 138, 0.28);
      transition: transform 0.16s ease, box-shadow 0.16s ease, filter 0.16s ease;
    }

    .preview-tile:hover {
      transform: translateY(-2px) scale(1.04);
      filter: brightness(1.15);
      box-shadow:
        -4px -4px 0px #050304,
        -6px -6px 12px rgba(0, 0, 0, 0.92),
        0 0 22px rgba(56, 189, 248, 0.42),
        inset 0 1px 0 rgba(255, 180, 185, 0.36);
    }

    .preview-tile:active {
      transform: scale(0.96);
    }

    .preview-tile svg {
      width: 34px;
      height: 34px;
    }

    /* Container das Bolhas que Surgem ao Clicar */
    .bubbles-panel {
      display: none;
      flex-direction: column;
      gap: 14px;
      width: 100%;
      max-width: 332px;
    }

    .bubbles-panel.visible {
      display: flex;
    }

    .bubbles-header {
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      color: #ff5a63;
      text-align: center;
      opacity: 0.95;
      margin-bottom: 2px;
    }

    @media (min-width: 760px) {
      .bubbles-header {
        text-align: left;
      }
    }

    .bubble-item {
      opacity: 0;
      transform: translateX(18px) scale(0.94);
      pointer-events: none;
      transition: opacity 0.36s ease, transform 0.36s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.2s ease, filter 0.2s ease;
    }

    .bubble-item.show {
      opacity: 1;
      transform: translateX(0) scale(1);
      pointer-events: auto;
    }

    .bubble-btn {
      width: 100%;
      border: none;
      text-decoration: none;
      cursor: pointer;
      padding: 13px 16px;
      border-radius: 999px;
      display: flex;
      align-items: center;
      gap: 13px;
      background: linear-gradient(135deg, rgba(42, 11, 15, 0.94) 0%, rgba(16, 11, 13, 0.97) 65%, rgba(8, 7, 9, 0.99) 100%);
      color: #ffffff;
      box-shadow:
        0 10px 24px rgba(0, 0, 0, 0.76),
        0 0 16px rgba(185, 20, 30, 0.18),
        inset 0 1px 0 rgba(255, 120, 128, 0.22);
    }

    .bubble-btn.bubble-mines {
      background:
        radial-gradient(circle at 20% 50%, rgba(185, 20, 32, 0.52) 0%, rgba(16, 9, 11, 0.98) 75%);
      box-shadow:
        0 12px 26px rgba(0, 0, 0, 0.8),
        0 0 20px rgba(220, 28, 42, 0.3),
        inset 0 1px 0 rgba(255, 160, 166, 0.28);
    }

    .bubble-btn.bubble-bacbo {
      background:
        radial-gradient(circle at 20% 50%, rgba(245, 158, 11, 0.28) 0%, rgba(28, 11, 15, 0.96) 55%, rgba(10, 7, 9, 0.99) 100%);
      box-shadow:
        0 12px 26px rgba(0, 0, 0, 0.82),
        0 0 20px rgba(245, 158, 11, 0.24),
        inset 0 1px 0 rgba(253, 224, 71, 0.28);
    }

    .bubble-btn:hover {
      transform: translateY(-1px) scale(1.015);
      filter: brightness(1.14);
    }

    .bubble-orb {
      width: 36px;
      height: 36px;
      border-radius: 50%;
      flex-shrink: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      background: linear-gradient(145deg, rgba(220, 30, 44, 0.28), rgba(255, 255, 255, 0.03));
      box-shadow: inset 0 1px 0 rgba(255, 180, 185, 0.25);
    }

    .bubble-texts {
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      text-align: left;
      gap: 3px;
      overflow: hidden;
      flex: 1;
    }

    .bubble-title {
      font-size: 12px;
      font-weight: 800;
      letter-spacing: 0.65px;
      text-transform: uppercase;
      color: #fff1f2;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .bubble-vip-tag {
      font-size: 9px;
      font-weight: 900;
      padding: 2px 7px;
      border-radius: 999px;
      background: rgba(245, 158, 11, 0.22);
      color: #fcd34d;
    }

    .bubble-vip-tag.unlocked {
      background: rgba(16, 185, 129, 0.22);
      color: #6ee7b7;
    }

    .bubble-sub {
      font-size: 10.5px;
      font-weight: 600;
      color: #a1a1aa;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 225px;
    }

    /* Capa Bonita do Mines */
    .mines-cover-card {
      background:
        radial-gradient(circle at 50% 15%, rgba(195, 22, 34, 0.32) 0%, rgba(13, 9, 11, 0.95) 68%),
        linear-gradient(180deg, #140b0d 0%, #070608 100%);
      border-radius: 22px;
      padding: 24px 18px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 14px;
      box-shadow:
        0 20px 44px rgba(0, 0, 0, 0.8),
        inset 0 1px 0 rgba(255, 110, 120, 0.24);
    }

    .cover-tag {
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 1.3px;
      text-transform: uppercase;
      color: #ff7b82;
      background: rgba(185, 20, 30, 0.16);
      padding: 5px 12px;
      border-radius: 999px;
    }

    .cover-showcase {
      display: flex;
      gap: 12px;
      padding: 2px 0;
    }

    .cover-tile {
      width: 56px;
      height: 56px;
      border: none;
      cursor: pointer;
      border-radius: 12px;
      background: linear-gradient(155deg, #2c1217 0%, #14090b 55%, #080405 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow:
        -4px -4px 0px #050304,
        -6px -6px 10px rgba(0, 0, 0, 0.88),
        0 0 16px rgba(225, 29, 46, 0.28),
        inset 0 1px 0 rgba(255, 140, 148, 0.28);
      transition: transform 0.16s ease, filter 0.16s ease;
    }

    .cover-tile:hover {
      transform: translateY(-2px) scale(1.04);
      filter: brightness(1.15);
    }

    .cover-tile svg {
      width: 34px;
      height: 34px;
    }

    /* Blocos Discretos no Painel do Mines */
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
    }

    .stat-card {
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.025) 0%, rgba(255, 255, 255, 0.008) 100%);
      border-radius: 14px;
      padding: 12px 8px;
      text-align: center;
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 6px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.045);
    }

    .stat-card.precision {
      background: linear-gradient(180deg, rgba(153, 27, 27, 0.14) 0%, rgba(255, 255, 255, 0.01) 100%);
      box-shadow: inset 0 1px 0 rgba(255, 110, 110, 0.1);
    }

    .stat-label {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      font-size: 10px;
      font-weight: 700;
      letter-spacing: 0.7px;
      color: #8e8e98;
      text-transform: uppercase;
    }

    .stat-value {
      font-size: 17px;
      font-weight: 800;
      color: #f4f4f5;
    }

    .stat-card.precision .stat-value {
      color: #ff4545;
      text-shadow: 0 0 12px rgba(255, 69, 69, 0.28);
    }

    .timer-box {
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.022) 0%, rgba(255, 255, 255, 0.006) 100%);
      border-radius: 12px;
      padding: 11px 14px 10px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
    }

    .timer-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12px;
      color: #8e8e98;
    }

    .timer-item strong {
      color: #e4e4e7;
      font-weight: 700;
      margin-left: 3px;
      font-variant-numeric: tabular-nums;
    }

    .timer-item.restante strong {
      color: #ff474b;
    }

    .progress-track {
      width: 100%;
      height: 3px;
      background: rgba(255, 255, 255, 0.05);
      border-radius: 99px;
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      width: 100%;
      background: linear-gradient(90deg, #991b1b, #ff3b3f, #fb7185);
      transition: width 1s linear;
    }

    .status-banner {
      text-align: center;
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.9px;
      text-transform: uppercase;
      color: #ff5256;
      background: linear-gradient(90deg, transparent 0%, rgba(185, 28, 28, 0.18) 50%, transparent 100%);
    }

    .status-banner.ativo {
      color: #ff6b72;
      background: linear-gradient(90deg, transparent 0%, rgba(220, 38, 38, 0.2) 50%, transparent 100%);
    }

    /* Grade 5x5 com Sombra Lateral e Superior */
    .grid-wrapper {
      display: flex;
      justify-content: center;
      padding: 8px 0 8px 6px;
    }

    .mines-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 11px;
      width: 100%;
      max-width: 345px;
    }

    .tile {
      position: relative;
      aspect-ratio: 1 / 1;
      background: linear-gradient(155deg, #24262e 0%, #14151a 55%, #0b0c0f 100%);
      border-radius: 10px;
      display: flex;
      justify-content: center;
      align-items: center;
      box-shadow:
        -4px -4px 0px #050507,
        -6px -6px 10px rgba(0, 0, 0, 0.88),
        4px 6px 12px rgba(0, 0, 0, 0.78),
        inset 0 1px 0 rgba(255, 255, 255, 0.13);
      transition: transform 0.22s ease, box-shadow 0.22s ease, background 0.22s ease;
    }

    .tile.diamond-tile {
      background: linear-gradient(155deg, #0d2b42 0%, #071929 55%, #040d16 100%);
      box-shadow:
        -4px -4px 0px #03070c,
        -6px -6px 10px rgba(0, 0, 0, 0.88),
        0 0 16px rgba(56, 189, 248, 0.26),
        inset 0 1px 0 rgba(186, 230, 253, 0.28);
      transform: translateY(-1px);
    }

    .tile svg {
      width: 64%;
      height: 64%;
      filter: drop-shadow(0 4px 7px rgba(0, 0, 0, 0.68));
    }

    /* Botão Principal: Mesclagem Preto e Vermelho Bem Puxada para o Preto */
    .btn-generate {
      width: 100%;
      padding: 16px 20px;
      border: none;
      border-radius: 15px;
      background:
        radial-gradient(ellipse 75% 110% at 50% 50%, rgba(155, 16, 24, 0.58) 0%, rgba(36, 7, 10, 0.85) 55%, rgba(9, 9, 12, 0.98) 100%),
        linear-gradient(90deg, #070709 0%, #1c080b 50%, #070709 100%);
      color: #ffffff;
      font-size: 14px;
      font-weight: 800;
      letter-spacing: 0.7px;
      text-transform: uppercase;
      cursor: pointer;
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 10px;
      box-shadow:
        0 12px 26px rgba(0, 0, 0, 0.78),
        0 0 18px rgba(130, 15, 22, 0.24),
        inset 0 1px 0 rgba(255, 120, 120, 0.16),
        inset 0 -2px 4px rgba(0, 0, 0, 0.75);
      transition: transform 0.15s ease, filter 0.2s ease;
    }

    .btn-generate:hover {
      filter: brightness(1.12);
    }

    .btn-generate:active {
      transform: scale(0.98);
    }

    .icon-vip-diamond {
      width: 15px;
      height: 15px;
      flex-shrink: 0;
    }

    .icon-btn-diamond {
      width: 22px;
      height: 22px;
      flex-shrink: 0;
    }

    /* ==================== ESTILOS EXCLUSIVOS DO BAC BO VIP ==================== */
    .bacbo-card {
      background:
        radial-gradient(circle at 50% 0%, rgba(190, 18, 28, 0.18) 0%, transparent 65%),
        linear-gradient(165deg, rgba(255, 255, 255, 0.03) 0%, rgba(10, 6, 7, 0.92) 100%);
      border-radius: 22px;
      padding: 20px 16px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      box-shadow:
        0 18px 40px rgba(0, 0, 0, 0.82),
        inset 0 1px 0 rgba(255, 90, 100, 0.22);
    }

    .auth-tabs {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      background: rgba(0, 0, 0, 0.45);
      padding: 5px;
      border-radius: 14px;
    }

    .auth-tab {
      border: none;
      background: transparent;
      color: #a1a1aa;
      font-size: 12px;
      font-weight: 800;
      padding: 10px 8px;
      border-radius: 10px;
      cursor: pointer;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      transition: all 0.2s ease;
    }

    .auth-tab.active {
      background: linear-gradient(135deg, #be123c, #7f1d1d);
      color: #ffffff;
      box-shadow: 0 4px 14px rgba(190, 18, 60, 0.38);
    }

    .offer-banner {
      background: linear-gradient(135deg, rgba(190, 18, 28, 0.26), rgba(245, 158, 11, 0.16));
      border-radius: 16px;
      padding: 15px 12px;
      text-align: center;
      box-shadow: inset 0 1px 0 rgba(253, 224, 71, 0.22);
    }

    .offer-old {
      font-size: 12px;
      color: #a1a1aa;
      text-decoration: line-through;
    }

    .offer-new {
      font-size: 24px;
      font-weight: 900;
      color: #fbbf24;
      margin: 2px 0;
      text-shadow: 0 0 14px rgba(251, 191, 36, 0.28);
    }

    .offer-badge {
      display: inline-block;
      margin-top: 4px;
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.8px;
      text-transform: uppercase;
      background: #dc2626;
      color: #ffffff;
      padding: 4px 10px;
      border-radius: 999px;
    }

    .vip-form {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .vip-input {
      width: 100%;
      border: none;
      border-radius: 12px;
      padding: 12px 14px;
      background: rgba(255, 255, 255, 0.05);
      color: #ffffff;
      font-size: 13px;
      outline: none;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }

    .vip-input:focus {
      box-shadow: 0 0 0 1.5px #ff474b, inset 0 1px 0 rgba(255, 255, 255, 0.12);
    }

    .pix-panel {
      display: none;
      flex-direction: column;
      gap: 10px;
      background: rgba(0, 0, 0, 0.45);
      border-radius: 14px;
      padding: 14px;
    }

    .pix-panel.active {
      display: flex;
    }

    .pix-qr {
      width: 170px;
      height: 170px;
      border-radius: 10px;
      background: #ffffff;
      padding: 6px;
      margin: 0 auto;
    }

    .pix-copy-box {
      background: #09080a;
      color: #e4e4e7;
      font-size: 11px;
      padding: 10px;
      border-radius: 10px;
      word-break: break-all;
    }

    .mini-actions {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }

    .btn-mini {
      border: none;
      border-radius: 10px;
      padding: 10px 8px;
      font-size: 11px;
      font-weight: 800;
      text-transform: uppercase;
      cursor: pointer;
      color: #ffffff;
      background: rgba(255, 255, 255, 0.08);
    }

    .btn-mini.highlight {
      background: linear-gradient(135deg, #059669, #047857);
    }

    .vip-feedback {
      font-size: 11.5px;
      font-weight: 600;
      color: #fcd34d;
      text-align: center;
      line-height: 1.4;
    }

    .plan-strip {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      background: rgba(16, 185, 129, 0.12);
      color: #6ee7b7;
      padding: 8px 12px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 700;
    }

    /* Indicador "Marque as opções" com setas para baixo */
    .mark-options-hint {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      font-size: 11px;
      font-weight: 900;
      letter-spacing: 0.9px;
      text-transform: uppercase;
      color: #ff9aa0;
      background: rgba(185, 20, 30, 0.22);
      padding: 6px 14px;
      border-radius: 999px;
      margin: 0 auto;
      box-shadow:
        0 0 14px rgba(220, 28, 42, 0.26),
        inset 0 1px 0 rgba(255, 190, 195, 0.25);
      animation: bounceArrow 1.3s ease-in-out infinite;
    }

    .mark-options-hint .down-arrows {
      color: #ff4d57;
      font-size: 12px;
      letter-spacing: 1px;
    }

    /* Botões de Cores do Bac Bo Aprimorados */
    .bacbo-colors-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 9px;
    }

    .color-pick-btn {
      border: none;
      border-radius: 14px;
      padding: 12px 6px;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 4px;
      color: #ffffff;
      transition: transform 0.15s ease, filter 0.15s ease;
    }

    .color-pick-btn:hover {
      transform: translateY(-2px);
      filter: brightness(1.12);
    }

    .color-pick-btn:active {
      transform: scale(0.96);
    }

    .color-pick-btn.player {
      background: radial-gradient(circle at 50% 0%, #3b82f6 0%, #1d4ed8 58%, #172554 100%);
      box-shadow: 0 8px 18px rgba(37, 99, 235, 0.36), inset 0 1px 0 rgba(191, 219, 254, 0.45);
    }

    .color-pick-btn.banker {
      background: radial-gradient(circle at 50% 0%, #ef4444 0%, #b91c1c 58%, #450a0a 100%);
      box-shadow: 0 8px 18px rgba(220, 38, 38, 0.36), inset 0 1px 0 rgba(254, 202, 202, 0.45);
    }

    .color-pick-btn.tie {
      background: radial-gradient(circle at 50% 0%, #fde047 0%, #eab308 58%, #713f12 100%);
      color: #111827;
      box-shadow: 0 8px 18px rgba(234, 179, 8, 0.34), inset 0 1px 0 rgba(254, 249, 195, 0.65);
    }

    .color-pick-icon {
      font-size: 18px;
      line-height: 1;
    }

    .color-pick-name {
      font-size: 11px;
      font-weight: 900;
      letter-spacing: 0.5px;
      text-transform: uppercase;
    }

    .color-pick-sub {
      font-size: 9.5px;
      font-weight: 700;
      opacity: 0.88;
    }

    /* Barra dos 10 Últimos Resultados */
    .bacbo-history-strip {
      display: grid;
      grid-template-columns: repeat(10, 1fr);
      gap: 5px;
    }

    .bacbo-chip {
      aspect-ratio: 1 / 1;
      border-radius: 9px;
      background: rgba(255, 255, 255, 0.04);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 10px;
      font-weight: 900;
      color: #71717a;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }

    .bacbo-chip.B {
      background: linear-gradient(145deg, #2563eb, #1e40af);
      color: #ffffff;
      box-shadow: 0 0 10px rgba(59, 130, 246, 0.42);
    }

    .bacbo-chip.R {
      background: linear-gradient(145deg, #dc2626, #991b1b);
      color: #ffffff;
      box-shadow: 0 0 10px rgba(239, 68, 68, 0.42);
    }

    .bacbo-chip.T {
      background: linear-gradient(145deg, #facc15, #ca8a04);
      color: #111827;
      box-shadow: 0 0 10px rgba(250, 204, 21, 0.42);
    }

    /* Card de Próxima Entrada + Green / Red ao Lado */
    .next-entry-box {
      background: linear-gradient(155deg, rgba(30, 12, 16, 0.94), rgba(11, 8, 10, 0.98));
      border-radius: 16px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      box-shadow: inset 0 1px 0 rgba(255, 110, 120, 0.22), 0 10px 24px rgba(0, 0, 0, 0.65);
    }

    .next-entry-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.9px;
      text-transform: uppercase;
      color: #fda4af;
    }

    .next-entry-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .next-entry-call {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 3px;
    }

    .next-entry-target {
      font-size: 15px;
      font-weight: 900;
      letter-spacing: 0.3px;
      color: #ffffff;
    }

    .next-entry-target.blue { color: #60a5fa; text-shadow: 0 0 12px rgba(96, 165, 250, 0.35); }
    .next-entry-target.red { color: #f87171; text-shadow: 0 0 12px rgba(248, 113, 113, 0.35); }

    .next-entry-reason {
      font-size: 11px;
      color: #a1a1aa;
      line-height: 1.35;
    }

    .result-side-btns {
      display: flex;
      flex-direction: column;
      gap: 6px;
      flex-shrink: 0;
    }

    .btn-outcome {
      border: none;
      border-radius: 10px;
      padding: 8px 12px;
      font-size: 11px;
      font-weight: 900;
      letter-spacing: 0.5px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      transition: transform 0.14s ease, filter 0.14s ease;
    }

    .btn-outcome:hover {
      transform: scale(1.04);
      filter: brightness(1.12);
    }

    .btn-outcome.green {
      background: linear-gradient(135deg, #10b981, #047857);
      color: #ffffff;
      box-shadow: 0 4px 12px rgba(16, 185, 129, 0.35);
    }

    .btn-outcome.red {
      background: linear-gradient(135deg, #ef4444, #991b1b);
      color: #ffffff;
      box-shadow: 0 4px 12px rgba(239, 68, 68, 0.35);
    }

    .scoreboard-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 11px;
      font-weight: 800;
      padding-top: 8px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
      color: #d4d4d8;
    }
  </style>
</head>
<body>

  <!-- Definições Globais de Ícones (Coroa Estilo Apple e Diamante Igual ao do Sinal) -->
  <svg width="0" height="0" style="position:absolute;pointer-events:none;" aria-hidden="true">
    <defs>
      <linearGradient id="signalGemTop" x1="12" y1="8" x2="52" y2="26" gradientUnits="userSpaceOnUse">
        <stop offset="0%" stop-color="#e0f2fe"/>
        <stop offset="55%" stop-color="#7dd3fc"/>
        <stop offset="100%" stop-color="#38bdf8"/>
      </linearGradient>
      <linearGradient id="signalGemLeft" x1="6" y1="24" x2="24" y2="54" gradientUnits="userSpaceOnUse">
        <stop offset="0%" stop-color="#38bdf8"/>
        <stop offset="100%" stop-color="#0284c7"/>
      </linearGradient>
      <linearGradient id="signalGemCenter" x1="32" y1="24" x2="32" y2="55" gradientUnits="userSpaceOnUse">
        <stop offset="0%" stop-color="#bae6fd"/>
        <stop offset="50%" stop-color="#0ea5e9"/>
        <stop offset="100%" stop-color="#0369a1"/>
      </linearGradient>
      <linearGradient id="signalGemRight" x1="40" y1="24" x2="58" y2="54" gradientUnits="userSpaceOnUse">
        <stop offset="0%" stop-color="#0284c7"/>
        <stop offset="100%" stop-color="#0c4a6e"/>
      </linearGradient>

      <linearGradient id="appleCrownGold" x1="8" y1="12" x2="56" y2="52" gradientUnits="userSpaceOnUse">
        <stop offset="0%" stop-color="#ffe77a"/>
        <stop offset="35%" stop-color="#ffc21a"/>
        <stop offset="75%" stop-color="#e38b00"/>
        <stop offset="100%" stop-color="#a85c00"/>
      </linearGradient>
      <linearGradient id="appleCrownBand" x1="10" y1="44" x2="54" y2="54" gradientUnits="userSpaceOnUse">
        <stop offset="0%" stop-color="#ffd54f"/>
        <stop offset="55%" stop-color="#f59e0b"/>
        <stop offset="100%" stop-color="#b45309"/>
      </linearGradient>
    </defs>
  </svg>

  <div class="stage-wrapper" id="stage-wrapper">
    <div class="app-container">

      <!-- 1. TELA INICIAL DE LUXO -->
      <section class="screen active" id="screen-lobby">
        <div class="top-bar">
          <div class="badge-online">
            <span class="dot-online"></span>
            SISTEMA ONLINE
          </div>
          <div class="badge-vip">
            METODO VIP
            <svg class="icon-vip-diamond" viewBox="0 0 64 64" fill="none">
              <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
              <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
              <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
              <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
            </svg>
          </div>
        </div>

        <div class="lobby-card">
          <div class="crown-emblem">
            <svg width="42" height="42" viewBox="0 0 64 64" fill="none">
              <path d="M8 43L12.5 18.5L23.5 30L32 13L40.5 30L51.5 18.5L56 43H8Z" fill="url(#appleCrownGold)" stroke="#fff3b0" stroke-width="1.4" stroke-linejoin="round"/>
              <path d="M13 21L23.5 32L32 16L40.5 32L51 21L54 41H10L13 21Z" fill="#ffffff" fill-opacity="0.16"/>
              <rect x="9.5" y="45" width="45" height="8" rx="4" fill="url(#appleCrownBand)" stroke="#fde68a" stroke-width="1.2"/>
              <rect x="11" y="46.2" width="42" height="2.4" rx="1.2" fill="#ffffff" fill-opacity="0.45"/>
              <circle cx="12.5" cy="16.5" r="4.2" fill="#ef4444" stroke="#fecaca" stroke-width="1.2"/>
              <circle cx="32" cy="11" r="4.8" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.3"/>
              <circle cx="51.5" cy="16.5" r="4.2" fill="#ef4444" stroke="#fecaca" stroke-width="1.2"/>
              <circle cx="21" cy="49" r="2.2" fill="#ef4444"/>
              <circle cx="32" cy="49" r="2.5" fill="#22c55e"/>
              <circle cx="43" cy="49" r="2.2" fill="#38bdf8"/>
            </svg>
          </div>

          <h1 class="luxury-title">Robo mines Sevenn</h1>

          <p class="luxury-sub">
            Metodo sevenn na casa rapaziada hora de forrar o bolso sevenn mandou avisar segue as alternativas ao lado
          </p>

          <!-- Clique Aqui com Seta Apontando para os Diamantes -->
          <div class="diamonds-trigger-area">
            <div class="click-hint">
              CLIQUE AQUI <span class="arrow-down">↓</span>
            </div>

            <div class="preview-row">
              <button type="button" class="preview-tile" onclick="revelarBolhasAoClicar()" aria-label="Clicar no diamante para abrir alternativas">
                <svg viewBox="0 0 64 64" fill="none">
                  <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
                  <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
                  <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
                  <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
                  <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
                </svg>
              </button>
              <button type="button" class="preview-tile" onclick="revelarBolhasAoClicar()" aria-label="Clicar no diamante para abrir alternativas">
                <svg viewBox="0 0 64 64" fill="none">
                  <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
                  <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
                  <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
                  <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
                  <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
                </svg>
              </button>
              <button type="button" class="preview-tile" onclick="revelarBolhasAoClicar()" aria-label="Clicar no diamante para abrir alternativas">
                <svg viewBox="0 0 64 64" fill="none">
                  <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
                  <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
                  <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
                  <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
                  <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
                </svg>
              </button>
            </div>
          </div>
        </div>
      </section>

      <!-- 2. CAPA BONITA DO MINES -->
      <section class="screen" id="screen-cover">
        <div class="top-bar">
          <div class="badge-online">
            <span class="dot-online"></span>
            MINES VIP
          </div>
          <div class="top-actions">
            <button class="btn-back" onclick="voltarLobby()">← INÍCIO</button>
          </div>
        </div>

        <div class="mines-cover-card">
          <span class="cover-tag">✦ EDIÇÃO EXCLUSIVA METODO SEVENN ✦</span>
          <h2 class="luxury-title">MINES SEVENN</h2>
          <p class="luxury-sub">
            Painel de sinais com leitura 5x5, precisão dinâmica e temporizador de entrada.
          </p>

          <div class="diamonds-trigger-area">
            <div class="click-hint">
              CLIQUE AQUI <span class="arrow-down">↓</span>
            </div>

            <div class="cover-showcase">
              <button type="button" class="cover-tile" onclick="revelarBolhasAoClicar()" aria-label="Clicar no diamante para abrir alternativas">
                <svg viewBox="0 0 64 64" fill="none">
                  <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
                  <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
                  <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
                  <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
                  <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
                </svg>
              </button>
              <button type="button" class="cover-tile" onclick="revelarBolhasAoClicar()" aria-label="Clicar no diamante para abrir alternativas">
                <svg viewBox="0 0 64 64" fill="none">
                  <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
                  <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
                  <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
                  <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
                  <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
                </svg>
              </button>
              <button type="button" class="cover-tile" onclick="revelarBolhasAoClicar()" aria-label="Clicar no diamante para abrir alternativas">
                <svg viewBox="0 0 64 64" fill="none">
                  <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
                  <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
                  <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
                  <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
                  <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
                </svg>
              </button>
            </div>
          </div>

          <button class="btn-generate" onclick="abrirSinalMines()">
            <svg class="icon-btn-diamond" viewBox="0 0 64 64" fill="none">
              <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
              <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
              <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
              <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
              <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
            </svg>
            ABRIR SINAL DO MINES
            <svg class="icon-btn-diamond" viewBox="0 0 64 64" fill="none">
              <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
              <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
              <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
              <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
              <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
            </svg>
          </button>
        </div>
      </section>

      <!-- 3. PAINEL DE SINAL DO MINES -->
      <main class="screen" id="screen-mines">
        <div class="top-bar">
          <div class="badge-online">
            <span class="dot-online"></span>
            SISTEMA ONLINE
          </div>
          <div class="top-actions">
            <button class="btn-back" onclick="abrirCapaMines()">← CAPA</button>
            <div class="badge-vip">
              METODO VIP
              <svg class="icon-vip-diamond" viewBox="0 0 64 64" fill="none">
                <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
                <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
                <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
                <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
              </svg>
            </div>
          </div>
        </div>

        <h1 class="luxury-title">Robo mines Sevenn</h1>

        <div class="stats-grid">
          <div class="stat-card precision">
            <div class="stat-label">PRECISÃO</div>
            <div class="stat-value" id="precision-value">82.28%</div>
          </div>

          <div class="stat-card">
            <div class="stat-label">TENTATIVAS</div>
            <div class="stat-value">3x</div>
          </div>

          <div class="stat-card">
            <div class="stat-label">MINAS</div>
            <div class="stat-value" id="mines-count">2 Minas</div>
          </div>
        </div>

        <div class="timer-box">
          <div class="timer-row">
            <span class="timer-item">Abertura<strong id="time-open">--:--:--</strong></span>
            <span class="timer-item restante">Restante<strong id="time-left">02:00</strong></span>
            <span class="timer-item">Expira<strong id="time-expire">--:--:--</strong></span>
          </div>
          <div class="progress-track">
            <div class="progress-fill" id="progress-bar"></div>
          </div>
        </div>

        <div class="status-banner ativo" id="status-banner">
          SINAL ATIVO — ENTRE AGORA
        </div>

        <div class="grid-wrapper">
          <div class="mines-grid" id="mines-grid"></div>
        </div>

        <button class="btn-generate" id="btn-generate" onclick="gerarNovoSinal()">
          <svg class="icon-btn-diamond" viewBox="0 0 64 64" fill="none">
            <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
            <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
            <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
            <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
            <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
          </svg>
          GERAR NOVO SINAL
          <svg class="icon-btn-diamond" viewBox="0 0 64 64" fill="none">
            <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
            <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
            <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
            <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
            <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
          </svg>
        </button>
      </main>

      <!-- 4. TELA DO BAC BO VIP (REGISTRE-SE / LOGIN / ANALISADOR 10 PADRÕES) -->
      <section class="screen" id="screen-bacbo">
        <div class="top-bar">
          <div class="badge-online">
            <span class="dot-online"></span>
            BAC BO VIP
          </div>
          <div class="top-actions">
            <button class="btn-back" onclick="voltarLobby()">← INÍCIO</button>
          </div>
        </div>

        <h1 class="luxury-title">Bac Bo VIP</h1>

        <!-- VISÃO TRANCADA: REGISTRE-SE (COMPRA PIX 2 MESES) E LOGIN -->
        <div class="bacbo-card" id="bacbo-locked-card">
          <p class="luxury-sub">
            Crie sua conta em <strong>Registre-se</strong> para liberar <strong>2 meses de acesso VIP</strong> via Pix ou entre com seu <strong>Login</strong>.
          </p>

          <div class="auth-tabs">
            <button type="button" class="auth-tab active" id="tab-reg" onclick="alternarAbaBacBo('register')">Registre-se</button>
            <button type="button" class="auth-tab" id="tab-log" onclick="alternarAbaBacBo('login')">Login</button>
          </div>

          <!-- ABA REGISTRE-SE -->
          <div id="bacbo-view-register" class="vip-form">
            <div class="offer-banner">
              <div class="offer-old">De R$ 297,90</div>
              <div class="offer-new">Por apenas R$ 39,90</div>
              <div class="offer-badge">Últimas oportunidades • 2 meses de acesso</div>
            </div>

            <input type="text" id="bb-reg-user" class="vip-input" placeholder="Crie seu login (ex: lucas77)" autocomplete="username" />
            <input type="password" id="bb-reg-pass" class="vip-input" placeholder="Crie sua senha" autocomplete="new-password" />
            <input type="email" id="bb-reg-email" class="vip-input" placeholder="Seu e-mail para o Pix" autocomplete="email" />

            <button type="button" class="btn-generate" onclick="registrarEGerarPixBacBo()">
              REGISTRAR E GERAR PIX • R$ 39,90
            </button>

            <div class="pix-panel" id="bb-pix-panel">
              <div style="font-size:11px; font-weight:800; color:#fcd34d; text-align:center;">
                Escaneie ou copie o Pix abaixo (liberação automática por 2 meses):
              </div>
              <img id="bb-pix-qr" class="pix-qr" alt="QR Code Pix" style="display:none;" />
              <div id="bb-pix-code" class="pix-copy-box">Aguardando código Pix...</div>
              <div class="mini-actions">
                <button type="button" class="btn-mini" onclick="copiarPixBacBo()">Copiar Código Pix</button>
                <button type="button" class="btn-mini highlight" onclick="verificarStatusPixBacBo(false)">Já Paguei • Liberar</button>
              </div>
            </div>

            <div id="bb-reg-feedback" class="vip-feedback"></div>
          </div>

          <!-- ABA LOGIN -->
          <div id="bacbo-view-login" class="vip-form" style="display:none;">
            <input type="text" id="bb-login-user" class="vip-input" placeholder="Digite seu login" autocomplete="username" />
            <input type="password" id="bb-login-pass" class="vip-input" placeholder="Digite sua senha" autocomplete="current-password" />
            <button type="button" class="btn-generate" onclick="fazerLoginBacBo()">
              ENTRAR NO BAC BO VIP
            </button>
            <div id="bb-login-feedback" class="vip-feedback"></div>
          </div>
        </div>

        <!-- VISÃO DESBLOQUEADA: ANALISADOR DOS 10 PADRÕES + GREEN/RED -->
        <div class="bacbo-card" id="bacbo-unlocked-card" style="display:none;">
          <div class="plan-strip">
            <span id="bb-plan-label">VIP Ativo</span>
            <button type="button" class="btn-back" style="padding:4px 9px; font-size:10px;" onclick="sairContaBacBo()">Sair</button>
          </div>

          <!-- MARQUE AS OPÇÕES COM SETAS PARA BAIXO -->
          <div class="mark-options-hint">
            <span class="down-arrows">↓</span>
            <span>Marque as opções</span>
            <span class="down-arrows">↓</span>
          </div>

          <!-- BOTÕES DE CORES APRIMORADOS -->
          <div class="bacbo-colors-grid">
            <button type="button" class="color-pick-btn player" onclick="registrarCorBacBo('B')">
              <span class="color-pick-icon">🔵</span>
              <span class="color-pick-name">AZUL</span>
              <span class="color-pick-sub">Player</span>
            </button>

            <button type="button" class="color-pick-btn banker" onclick="registrarCorBacBo('R')">
              <span class="color-pick-icon">🔴</span>
              <span class="color-pick-name">VERMELHO</span>
              <span class="color-pick-sub">Banker</span>
            </button>

            <button type="button" class="color-pick-btn tie" onclick="registrarCorBacBo('T')">
              <span class="color-pick-icon">🟡</span>
              <span class="color-pick-name">EMPATE</span>
              <span class="color-pick-sub">Tie</span>
            </button>
          </div>

          <!-- BARRA COM OS 10 ÚLTIMOS PADRÕES -->
          <div class="bacbo-history-strip" id="bb-history-strip"></div>

          <!-- PRÓXIMA ENTRADA + GREEN / RED AO LADO -->
          <div class="next-entry-box">
            <div class="next-entry-header">
              <span>🎯 PRÓXIMO JOGO RECOMENDADO</span>
              <span id="bb-confidence-tag">--%</span>
            </div>

            <div class="next-entry-row">
              <div class="next-entry-call">
                <div class="next-entry-target" id="bb-next-target">Marque as cores acima</div>
                <div class="next-entry-reason" id="bb-next-reason">
                  A cada cor marcada, o robô lê os últimos 10 padrões e libera a entrada.
                </div>
              </div>

              <!-- BOTÕES GREEN E RED AO LADO -->
              <div class="result-side-btns">
                <button type="button" class="btn-outcome green" onclick="marcarResultadoEntrada('GREEN')">
                  GREEN ✅
                </button>
                <button type="button" class="btn-outcome red" onclick="marcarResultadoEntrada('RED')">
                  RED ❌
                </button>
              </div>
            </div>

            <div class="scoreboard-row">
              <span id="bb-scoreboard">Placar: 0 GREEN ✅ • 0 RED ❌</span>
              <button type="button" class="btn-back" style="padding:4px 9px; font-size:10px;" onclick="limparHistoricoBacBo()">Limpar</button>
            </div>
          </div>
        </div>
      </section>

    </div>

    <!-- AS BOLHAS QUE SURGEM QUANDO A PESSOA CLICA -->
    <aside class="bubbles-panel" id="bubbles-panel" aria-label="Alternativas">
      <div class="bubbles-header">✦ ALTERNATIVAS</div>

      <div class="bubble-item" id="bubble-1">
        <button type="button" class="bubble-btn bubble-mines" onclick="abrirSinalMines()">
          <span class="bubble-orb">
            <svg width="20" height="20" viewBox="0 0 64 64" fill="none">
              <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
              <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
              <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
              <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
            </svg>
          </span>
          <span class="bubble-texts">
            <span class="bubble-title">1. MINES</span>
            <span class="bubble-sub">Abrir sinal mines</span>
          </span>
        </button>
      </div>

      <div class="bubble-item" id="bubble-2">
        <button type="button" class="bubble-btn bubble-bacbo" onclick="abrirBacBoVip()">
          <span class="bubble-orb" id="bb-bubble-orb">🔒</span>
          <span class="bubble-texts">
            <span class="bubble-title">
              2. BAC BO VIP
              <span class="bubble-vip-tag" id="bb-bubble-tag">VIP</span>
            </span>
            <span class="bubble-sub" id="bb-bubble-sub">De R$ 297,90 por R$ 39,90</span>
          </span>
        </button>
      </div>

      <div class="bubble-item" id="bubble-3">
        <a href="https://www.instagram.com/gelife._sevenn?lqvp=dnJ4Y3RsMzRpczVm&utm_source=qr" target="_blank" rel="noopener noreferrer" class="bubble-btn">
          <span class="bubble-orb">📸</span>
          <span class="bubble-texts">
            <span class="bubble-title">📸 INSTAGRAM</span>
            <span class="bubble-sub">@gelife._sevenn</span>
          </span>
        </a>
      </div>

      <div class="bubble-item" id="bubble-4">
        <a href="https://www.tiktok.com/@gelife77" target="_blank" rel="noopener noreferrer" class="bubble-btn">
          <span class="bubble-orb">🎵</span>
          <span class="bubble-texts">
            <span class="bubble-title">🎵 TIKTOK</span>
            <span class="bubble-sub">@gelife77</span>
          </span>
        </a>
      </div>

      <div class="bubble-item" id="bubble-5">
        <a href="https://t.me/metodo777seven" target="_blank" rel="noopener noreferrer" class="bubble-btn">
          <span class="bubble-orb">✈️</span>
          <span class="bubble-texts">
            <span class="bubble-title">5. TELEGRAM</span>
            <span class="bubble-sub">Canal oficial</span>
          </span>
        </a>
      </div>

      <div class="bubble-item" id="bubble-6">
        <a href="https://nm-kowalski.bet/?id=17821405¤cy=BRL&type=2" target="_blank" rel="noopener noreferrer" class="bubble-btn">
          <span class="bubble-orb">
            <svg width="20" height="20" viewBox="0 0 64 64" fill="none">
              <path d="M8 43L12.5 18.5L23.5 30L32 13L40.5 30L51.5 18.5L56 43H8Z" fill="url(#appleCrownGold)"/>
              <rect x="9.5" y="45" width="45" height="8" rx="4" fill="url(#appleCrownBand)"/>
            </svg>
          </span>
          <span class="bubble-texts">
            <span class="bubble-title">6. PLATAFORMA</span>
            <span class="bubble-sub">Acessar plataforma</span>
          </span>
        </a>
      </div>
    </aside>
  </div>

  <script>
    const stageWrapperEl = document.getElementById('stage-wrapper');
    const bubblesPanelEl = document.getElementById('bubbles-panel');

    const screenLobbyEl = document.getElementById('screen-lobby');
    const screenCoverEl = document.getElementById('screen-cover');
    const screenMinesEl = document.getElementById('screen-mines');
    const screenBacBoEl = document.getElementById('screen-bacbo');

    const gridEl = document.getElementById('mines-grid');
    const precisionEl = document.getElementById('precision-value');
    const minesCountEl = document.getElementById('mines-count');
    const timeOpenEl = document.getElementById('time-open');
    const timeLeftEl = document.getElementById('time-left');
    const timeExpireEl = document.getElementById('time-expire');
    const progressBarEl = document.getElementById('progress-bar');
    const statusBannerEl = document.getElementById('status-banner');

    function revelarBolhasAoClicar() {
      stageWrapperEl.classList.add('with-bubbles');
      bubblesPanelEl.classList.add('visible');

      const bubbleIds = ['bubble-1', 'bubble-2', 'bubble-3', 'bubble-4', 'bubble-5', 'bubble-6'];
      bubbleIds.forEach((id, idx) => {
        setTimeout(() => {
          const el = document.getElementById(id);
          if (el) el.classList.add('show');
        }, idx * 80);
      });
    }

    function esconderTodasTelas() {
      screenLobbyEl.classList.remove('active');
      screenCoverEl.classList.remove('active');
      screenMinesEl.classList.remove('active');
      screenBacBoEl.classList.remove('active');
    }

    function voltarLobby() {
      esconderTodasTelas();
      screenLobbyEl.classList.add('active');
    }

    function abrirCapaMines() {
      esconderTodasTelas();
      screenCoverEl.classList.add('active');
    }

    function abrirSinalMines() {
      esconderTodasTelas();
      screenMinesEl.classList.add('active');
      gerarNovoSinal();
    }

    function abrirBacBoVip() {
      esconderTodasTelas();
      screenBacBoEl.classList.add('active');
      atualizarEstadoAcessoBacBo();
    }

    const bombSVG = `
      <svg viewBox="0 0 64 64" fill="none">
        <defs>
          <radialGradient id="bombMetal" cx="32%" cy="28%" r="68%">
            <stop offset="0%" stop-color="#8e8e98"/>
            <stop offset="45%" stop-color="#27272c"/>
            <stop offset="88%" stop-color="#0d0d10"/>
            <stop offset="100%" stop-color="#050507"/>
          </radialGradient>
          <radialGradient id="sparkCore" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="#ffffff"/>
            <stop offset="45%" stop-color="#fde047"/>
            <stop offset="100%" stop-color="#ea580c"/>
          </radialGradient>
        </defs>
        <path d="M41 19C43 13.5 47.5 11.5 52 11.5" stroke="#d4d4d8" stroke-width="3.6" stroke-linecap="round"/>
        <rect x="35.5" y="15.5" width="9" height="6.5" rx="1.8" transform="rotate(35 35.5 15.5)" fill="#52525b"/>
        <circle cx="29" cy="36" r="19" fill="url(#bombMetal)"/>
        <ellipse cx="21.5" cy="27.5" rx="5.2" ry="2.8" transform="rotate(-35 21.5 27.5)" fill="#ffffff" fill-opacity="0.32"/>
        <circle cx="52.5" cy="11.5" r="5.5" fill="url(#sparkCore)"/>
      </svg>
    `;

    const diamondSVG = `
      <svg viewBox="0 0 64 64" fill="none">
        <path d="M16 10H48L59 25L32 55L5 25L16 10Z" fill="url(#signalGemCenter)"/>
        <path d="M16 10H48L42 25H22L16 10Z" fill="url(#signalGemTop)"/>
        <path d="M5 25H22L32 55L5 25Z" fill="url(#signalGemLeft)"/>
        <path d="M59 25H42L32 55L59 25Z" fill="url(#signalGemRight)"/>
        <path d="M22 25H42L32 55L22 25Z" fill="#7dd3fc" fill-opacity="0.28"/>
        <path d="M16 10H48L59 25L32 55L5 25L16 10Z" stroke="#bae6fd" stroke-opacity="0.5" stroke-width="1.2" stroke-linejoin="round"/>
      </svg>
    `;

    let countdownInterval = null;
    const SIGNAL_DURATION = 120;

    function formatarHora(date) {
      return date.toTimeString().split(' ')[0];
    }

    function formatarMinutosSegundos(segundos) {
      const min = String(Math.floor(segundos / 60)).padStart(2, '0');
      const sec = String(segundos % 60).padStart(2, '0');
      return `${min}:${sec}`;
    }

    function iniciarCronometro() {
      if (countdownInterval) clearInterval(countdownInterval);

      const agora = new Date();
      const expira = new Date(agora.getTime() + SIGNAL_DURATION * 1000);

      timeOpenEl.textContent = formatarHora(agora);
      timeExpireEl.textContent = formatarHora(expira);

      let restante = SIGNAL_DURATION;
      timeLeftEl.textContent = formatarMinutosSegundos(restante);
      progressBarEl.style.width = '100%';

      statusBannerEl.textContent = 'SINAL ATIVO — ENTRE AGORA';
      statusBannerEl.classList.add('ativo');

      countdownInterval = setInterval(() => {
        restante--;

        if (restante <= 0) {
          clearInterval(countdownInterval);
          timeLeftEl.textContent = '00:00';
          progressBarEl.style.width = '0%';
          statusBannerEl.textContent = 'SINAL EXPIRADO — GERE OUTRO';
          statusBannerEl.classList.remove('ativo');
          return;
        }

        timeLeftEl.textContent = formatarMinutosSegundos(restante);
        const percentual = (restante / SIGNAL_DURATION) * 100;
        progressBarEl.style.width = `${percentual}%`;
      }, 1000);
    }

    function gerarNovoSinal() {
      const precisao = (Math.random() * (99 - 70) + 70).toFixed(2);
      precisionEl.textContent = `${precisao}%`;

      const opcoesMinas = [2, 3];
      const minasSelecionadas = opcoesMinas[Math.floor(Math.random() * opcoesMinas.length)];
      minesCountEl.textContent = `${minasSelecionadas} Minas`;

      const indices = Array.from({ length: 25 }, (_, i) => i);
      for (let i = indices.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [indices[i], indices[j]] = [indices[j], indices[i]];
      }
      const marcados = new Set(indices.slice(0, 3));

      gridEl.innerHTML = '';
      for (let i = 0; i < 25; i++) {
        const tile = document.createElement('div');
        const isDiamond = marcados.has(i);
        tile.className = isDiamond ? 'tile diamond-tile' : 'tile';
        tile.innerHTML = isDiamond ? diamondSVG : bombSVG;
        gridEl.appendChild(tile);
      }

      iniciarCronometro();
    }

    /* ==================== LÓGICA DO BAC BO VIP ==================== */
    const BACKEND_URL = "https://bacbo-pix-api-production.up.railway.app";
    const BB_USERS_KEY = "sevenn_bb_users_v3";
    const BB_SESSION_KEY = "sevenn_bb_session_v3";
    const BB_HISTORY_KEY = "sevenn_bb_history_v3";
    const BB_SCORE_KEY = "sevenn_bb_score_v3";
    const TWO_MONTHS_MS = 60 * 24 * 60 * 60 * 1000;

    const MASTER_USER = "admin";
    const MASTER_PASS = "sevenn77";

    let bbPendingUser = null;
    let bbCurrentPaymentId = null;
    let bbPollTimer = null;
    let bbHistory = JSON.parse(localStorage.getItem(BB_HISTORY_KEY) || "[]");
    let bbScore = JSON.parse(localStorage.getItem(BB_SCORE_KEY) || '{"greens":0,"reds":0}');
    let bbLastSuggestedColor = null;
    let bbCycleOffset = 0;
    let bbRenderSeq = 0;

    function getUsersDB() {
      return JSON.parse(localStorage.getItem(BB_USERS_KEY) || "{}");
    }

    function saveUsersDB(db) {
      localStorage.setItem(BB_USERS_KEY, JSON.stringify(db));
    }

    function getActiveSession() {
      const session = JSON.parse(localStorage.getItem(BB_SESSION_KEY) || "null");
      if (!session) return null;
      if (session.username === MASTER_USER) return session;
      if (session.expiresAt && Date.now() > session.expiresAt) {
        localStorage.removeItem(BB_SESSION_KEY);
        return null;
      }
      return session;
    }

    function alternarAbaBacBo(tab) {
      const isReg = tab === "register";
      document.getElementById("tab-reg").classList.toggle("active", isReg);
      document.getElementById("tab-log").classList.toggle("active", !isReg);
      document.getElementById("bacbo-view-register").style.display = isReg ? "flex" : "none";
      document.getElementById("bacbo-view-login").style.display = isReg ? "none" : "flex";
    }

    function ativarContaPagaBacBo(username, password, email) {
      const db = getUsersDB();
      const expiresAt = Date.now() + TWO_MONTHS_MS;
      db[username] = { username, password, email, expiresAt };
      saveUsersDB(db);

      localStorage.setItem(BB_SESSION_KEY, JSON.stringify({ username, expiresAt }));
      if (bbPollTimer) {
        clearInterval(bbPollTimer);
        bbPollTimer = null;
      }
      atualizarEstadoAcessoBacBo();
    }

    function fazerLoginBacBo() {
      const user = (document.getElementById("bb-login-user").value || "").trim().toLowerCase();
      const pass = (document.getElementById("bb-login-pass").value || "").trim();
      const msg = document.getElementById("bb-login-feedback");

      if (!user || !pass) {
        msg.textContent = "Preencha seu login e sua senha.";
        return;
      }

      if (user === MASTER_USER && pass === MASTER_PASS) {
        msg.textContent = "";
        localStorage.setItem(BB_SESSION_KEY, JSON.stringify({ username: MASTER_USER, expiresAt: null }));
        atualizarEstadoAcessoBacBo();
        return;
      }

      const db = getUsersDB();
      const account = db[user];
      if (!account || account.password !== pass) {
        msg.textContent = "Login ou senha incorretos. Se ainda não comprou, acesse Registre-se.";
        return;
      }

      if (Date.now() > account.expiresAt) {
        msg.textContent = "Seu acesso de 2 meses expirou. Renove na aba Registre-se.";
        return;
      }

      msg.textContent = "";
      localStorage.setItem(BB_SESSION_KEY, JSON.stringify({ username: account.username, expiresAt: account.expiresAt }));
      atualizarEstadoAcessoBacBo();
    }

    function sairContaBacBo() {
      localStorage.removeItem(BB_SESSION_KEY);
      document.getElementById("bb-login-user").value = "";
      document.getElementById("bb-login-pass").value = "";
      atualizarEstadoAcessoBacBo();
    }

    function atualizarEstadoAcessoBacBo() {
      const session = getActiveSession();
      const lockedCard = document.getElementById("bacbo-locked-card");
      const unlockedCard = document.getElementById("bacbo-unlocked-card");
      const planLabel = document.getElementById("bb-plan-label");

      const bubbleOrb = document.getElementById("bb-bubble-orb");
      const bubbleTag = document.getElementById("bb-bubble-tag");
      const bubbleSub = document.getElementById("bb-bubble-sub");

      if (session) {
        lockedCard.style.display = "none";
        unlockedCard.style.display = "flex";

        if (session.username === MASTER_USER) {
          planLabel.textContent = `Conta: ${session.username} • Acesso Ilimitado`;
        } else {
          const validDate = new Date(session.expiresAt).toLocaleDateString("pt-BR");
          planLabel.textContent = `Conta: ${session.username} • Válido até ${validDate}`;
        }

        if (bubbleOrb) bubbleOrb.textContent = "🎲";
        if (bubbleTag) {
          bubbleTag.textContent = "LIBERADO";
          bubbleTag.classList.add("unlocked");
        }
        if (bubbleSub) bubbleSub.textContent = "Analisador 10 padrões ativo";

        renderizarBacBoPainel();
      } else {
        lockedCard.style.display = "flex";
        unlockedCard.style.display = "none";

        if (bubbleOrb) bubbleOrb.textContent = "🔒";
        if (bubbleTag) {
          bubbleTag.textContent = "VIP";
          bubbleTag.classList.remove("unlocked");
        }
        if (bubbleSub) bubbleSub.textContent = "De R$ 297,90 por R$ 39,90";
      }
    }

    async function registrarEGerarPixBacBo() {
      const username = (document.getElementById("bb-reg-user").value || "").trim().toLowerCase();
      const password = (document.getElementById("bb-reg-pass").value || "").trim();
      const email = (document.getElementById("bb-reg-email").value || "").trim();
      const msg = document.getElementById("bb-reg-feedback");

      if (!username || username.length < 3) {
        msg.textContent = "Crie um login com pelo menos 3 caracteres.";
        return;
      }
      if (username === MASTER_USER) {
        msg.textContent = "Esse login já está reservado. Escolha outro.";
        return;
      }
      if (!password || password.length < 4) {
        msg.textContent = "Crie uma senha com pelo menos 4 caracteres.";
        return;
      }
      if (!email || !email.includes("@")) {
        msg.textContent = "Digite um e-mail válido para gerar o Pix.";
        return;
      }

      bbPendingUser = { username, password, email };
      msg.textContent = "Gerando Pix de R$ 39,90 (acesso de 2 meses)...";

      try {
        const res = await fetch(`${BACKEND_URL}/criar-pix`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ email })
        });
        const data = await res.json();
        if (!res.ok) {
          throw new Error(data.detail || "Falha ao criar Pix.");
        }

        bbCurrentPaymentId = data.payment_id;
        document.getElementById("bb-pix-panel").classList.add("active");
        document.getElementById("bb-pix-code").textContent = data.pix_copia_cola || "Código Pix indisponível";

        const qrEl = document.getElementById("bb-pix-qr");
        if (data.qr_code_base64) {
          qrEl.src = `data:image/png;base64,${data.qr_code_base64}`;
          qrEl.style.display = "block";
        } else {
          qrEl.style.display = "none";
        }

        msg.textContent = `Pix criado (ID: ${bbCurrentPaymentId}). Assim que pagar, sua conta libera por 2 meses.`;

        if (bbPollTimer) clearInterval(bbPollTimer);
        bbPollTimer = setInterval(() => verificarStatusPixBacBo(true), 4000);
      } catch (err) {
        msg.textContent = `Erro ao gerar Pix: ${err.message}`;
      }
    }

    async function verificarStatusPixBacBo(silent = false) {
      if (!bbCurrentPaymentId || !bbPendingUser) return;
      const msg = document.getElementById("bb-reg-feedback");

      try {
        const res = await fetch(`${BACKEND_URL}/status-pix/${bbCurrentPaymentId}`);
        const data = await res.json();
        if (data.aprovado) {
          msg.textContent = "Pagamento aprovado! Liberando seus 2 meses VIP...";
          ativarContaPagaBacBo(bbPendingUser.username, bbPendingUser.password, bbPendingUser.email);
        } else if (!silent) {
          msg.textContent = `Status atual: ${data.status || "pendente"}. Aguardando confirmação do Pix.`;
        }
      } catch (err) {
        if (!silent) {
          msg.textContent = `Erro ao verificar pagamento: ${err.message}`;
        }
      }
    }

    function copiarPixBacBo() {
      const code = document.getElementById("bb-pix-code").textContent;
      if (!code) return;
      navigator.clipboard.writeText(code);
      document.getElementById("bb-reg-feedback").textContent = "Código Pix copiado!";
    }

    function registrarCorBacBo(code) {
      bbHistory.push(code);
      if (bbHistory.length > 10) {
        bbHistory = bbHistory.slice(bbHistory.length - 10);
      }
      bbCycleOffset = 0;
      localStorage.setItem(BB_HISTORY_KEY, JSON.stringify(bbHistory));
      renderizarBacBoPainel();
    }

    function marcarResultadoEntrada(outcome) {
      if (bbHistory.length === 0) return;

      if (outcome === "GREEN") {
        bbScore.greens++;
        if (bbLastSuggestedColor) {
          bbHistory.push(bbLastSuggestedColor);
        }
      } else {
        bbScore.reds++;
        if (bbLastSuggestedColor) {
          const inverted = bbLastSuggestedColor === "B" ? "R" : "B";
          bbHistory.push(inverted);
        }
        bbCycleOffset++;
      }

      if (bbHistory.length > 10) {
        bbHistory = bbHistory.slice(bbHistory.length - 10);
      }

      localStorage.setItem(BB_HISTORY_KEY, JSON.stringify(bbHistory));
      localStorage.setItem(BB_SCORE_KEY, JSON.stringify(bbScore));
      renderizarBacBoPainel(outcome);
    }

    function limparHistoricoBacBo() {
      bbRenderSeq++;
      bbHistory = [];
      bbScore = { greens: 0, reds: 0 };
      bbCycleOffset = 0;
      localStorage.removeItem(BB_HISTORY_KEY);
      localStorage.removeItem(BB_SCORE_KEY);
      renderizarBacBoPainel();
    }

    function calcularProximaEntradaBacBo(items) {
      if (items.length === 0) {
        bbLastSuggestedColor = null;
        return {
          pick: null,
          targetText: "Aguardando cores da mesa",
          targetClass: "",
          confidence: "--%",
          reason: "Marque as opções acima para gerar o próximo jogo."
        };
      }

      const nonTie = items.filter(x => x !== "T");
      const last = nonTie[nonTie.length - 1] || "B";
      const opp = last === "B" ? "R" : "B";

      let streak = 0;
      for (let i = nonTie.length - 1; i >= 0; i--) {
        if (nonTie[i] === last) streak++;
        else break;
      }

      let tieGap = 0;
      for (let i = items.length - 1; i >= 0; i--) {
        if (items[i] === "T") break;
        tieGap++;
      }

      const blueCount = items.filter(x => x === "B").length;
      const redCount = items.filter(x => x === "R").length;
      const totalColored = Math.max(1, blueCount + redCount);
      const dominant = blueCount >= redCount ? "B" : "R";
      const dominantShare = Math.max(blueCount, redCount) / totalColored;

      const tail4 = nonTie.slice(-4);
      const isAlternating =
        tail4.length === 4 &&
        tail4[0] !== tail4[1] &&
        tail4[1] !== tail4[2] &&
        tail4[2] !== tail4[3];

      let scoreB = 50;
      let scoreR = 50;
      let patternName = "Fluxo Curto";

      if (streak >= 4) {
        if (last === "B") { scoreR += 24; scoreB -= 14; }
        else { scoreB += 24; scoreR -= 14; }
        patternName = `Quebra de Sequência (${streak}x)`;
      } else if (isAlternating) {
        if (opp === "B") scoreB += 20;
        else scoreR += 20;
        patternName = "Xadrez 1x1";
      } else if (dominantShare >= 0.7 && items.length >= 5) {
        if (dominant === "B") scoreB += 18;
        else scoreR += 18;
        patternName = "Surf de Tendência";
      } else {
        if (last === "B") scoreB += 10;
        else scoreR += 10;
        patternName = "Continuidade de Fluxo";
      }

      let pick = scoreB >= scoreR ? "B" : "R";
      if (bbCycleOffset % 2 === 1) {
        pick = pick === "B" ? "R" : "B";
      }

      bbLastSuggestedColor = pick;
      const isBlue = pick === "B";
      const confidence = Math.min(94, Math.max(61, Math.round(Math.abs(scoreB - scoreR) + 66)));
      const tieHint = tieGap >= 7 ? " • Proteção leve no 🟡 Empate" : "";

      return {
        pick,
        targetText: isBlue ? "🔵 ENTRAR NO AZUL (PLAYER)" : "🔴 ENTRAR NO VERMELHO (BANKER)",
        targetClass: isBlue ? "blue" : "red",
        confidence: `${confidence}%`,
        reason: `Leitura: ${patternName} (${items.length}/10)${tieHint}`
      };
    }

    async function consultarBackendBacBo(items, fallbackSignal) {
      if (!items || items.length === 0) return fallbackSignal;

      try {
        const res = await fetch(`${BACKEND_URL}/analisar-bacbo`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            ultimas_10: items,
            greens: bbScore.greens,
            reds: bbScore.reds,
            cycle_offset: bbCycleOffset,
            fallback_pick: fallbackSignal.pick,
            fallback_reason: fallbackSignal.reason
          })
        });

        if (!res.ok) return fallbackSignal;
        const data = await res.json();
        if (data.pick !== "B" && data.pick !== "R") return fallbackSignal;

        const isBlue = data.pick === "B";
        const conf = Number.isFinite(Number(data.confidence))
          ? Math.min(94, Math.max(60, Math.round(Number(data.confidence))))
          : parseInt(fallbackSignal.confidence, 10) || 75;

        bbLastSuggestedColor = data.pick;
        return {
          pick: data.pick,
          targetText: isBlue ? "🔵 ENTRAR NO AZUL (PLAYER)" : "🔴 ENTRAR NO VERMELHO (BANKER)",
          targetClass: isBlue ? "blue" : "red",
          confidence: `${conf}%`,
          reason: data.pattern || fallbackSignal.reason
        };
      } catch (_) {
        return fallbackSignal;
      }
    }

    function aplicarSinalBacBoNaTela(signal, lastOutcome = null) {
      const targetEl = document.getElementById("bb-next-target");
      targetEl.textContent = signal.targetText;
      targetEl.className = "next-entry-target" + (signal.targetClass ? ` ${signal.targetClass}` : "");

      document.getElementById("bb-confidence-tag").textContent = `PRECISÃO ${signal.confidence}`;

      const prefix = lastOutcome === "GREEN"
        ? "✅ GREEN registrado! Nova entrada liberada — "
        : lastOutcome === "RED"
          ? "❌ RED registrado! Próxima recuperação — "
          : "";
      document.getElementById("bb-next-reason").textContent = prefix + signal.reason;

      document.getElementById("bb-scoreboard").textContent =
        `Placar: ${bbScore.greens} GREEN ✅ • ${bbScore.reds} RED ❌`;
    }

    async function renderizarBacBoPainel(lastOutcome = null) {
      const seq = ++bbRenderSeq;
      const snapshot = [...bbHistory];
      const strip = document.getElementById("bb-history-strip");
      strip.innerHTML = "";

      for (let i = 0; i < 10; i++) {
        const chip = document.createElement("div");
        const val = snapshot[i];
        if (val) {
          chip.className = `bacbo-chip ${val}`;
          chip.textContent = val === "B" ? "AZU" : val === "R" ? "VER" : "EMP";
        } else {
          chip.className = "bacbo-chip";
          chip.textContent = i + 1;
        }
        strip.appendChild(chip);
      }

      const localSignal = calcularProximaEntradaBacBo(snapshot);
      aplicarSinalBacBoNaTela(localSignal, lastOutcome);

      if (snapshot.length > 0) {
        const backendSignal = await consultarBackendBacBo(snapshot, localSignal);
        if (seq === bbRenderSeq) {
          aplicarSinalBacBoNaTela(backendSignal, lastOutcome);
        }
      }
    }

    gerarNovoSinal();
    atualizarEstadoAcessoBacBo();
  </script>
</body>
</html>
