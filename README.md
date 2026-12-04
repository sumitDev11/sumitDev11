<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="280" height="280" viewBox="0 0 280 280">
  <defs>
    <clipPath id="circle"><circle cx="140" cy="140" r="100"/></clipPath>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#00FF9C"/>
      <stop offset="100%" stop-color="#2F81F7"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <style>
    .spin     { transform-origin: 140px 140px; animation: spin 8s linear infinite; }
    .spin-rev { transform-origin: 140px 140px; animation: spin 14s linear infinite reverse; }
    .pulse    { transform-origin: 140px 140px; animation: pulse 2.4s ease-in-out infinite; }
    @keyframes spin  { to { transform: rotate(360deg); } }
    @keyframes pulse { 0%,100% { opacity: .35; transform: scale(1); }
                       50%     { opacity: .95; transform: scale(1.04); } }
  </style>

  <!-- pulsing glow ring -->
  <circle class="pulse" cx="140" cy="140" r="112" fill="none" stroke="#00FF9C" stroke-width="2" filter="url(#glow)"/>
  <!-- spinning gradient ring -->
  <circle class="spin" cx="140" cy="140" r="122" fill="none" stroke="url(#ring)" stroke-width="4" stroke-dasharray="60 24" stroke-linecap="round"/>
  <!-- counter-spinning dotted ring -->
  <circle class="spin-rev" cx="140" cy="140" r="132" fill="none" stroke="#00FF9C" stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="4 10"/>

  <!-- photo -->
  <circle cx="140" cy="140" r="104" fill="#0D1117"/>
  <image x="40" y="40" width="200" height="200" preserveAspectRatio="xMidYMid slice" clip-path="url(#circle)"
         href="data:image/jpeg;base64,PASTE_BASE64_HERE"
         xlink:href="data:image/jpeg;base64,PASTE_BASE64_HERE"/>

  <!-- orbiting signal dot -->
  <g class="spin"><circle cx="140" cy="18" r="6" fill="#00FF9C" filter="url(#glow)"/></g>
</svg>
