

"use client";

function CyberSpider() {
  return (
    <svg viewBox="0 0 100 100" fill="none">
      <g
        stroke="#22d3ee"
        strokeWidth="3"
        strokeLinecap="round"
        strokeLinejoin="round"
      >
        <path d="M39 39 L17 22 L8 34" className="spider-leg" />
        <path d="M35 49 L12 48 L5 61" className="spider-leg" />
        <path d="M38 58 L18 76 L9 75" className="spider-leg" />
        <path d="M61 39 L83 22 L92 34" className="spider-leg" />
        <path d="M65 49 L88 48 L95 61" className="spider-leg" />
        <path d="M62 58 L82 76 L91 75" className="spider-leg" />

        <ellipse cx="50" cy="52" rx="17" ry="23" fill="#083344" />
        <circle cx="50" cy="27" r="11" fill="#164e63" />

        <circle cx="44" cy="26" r="3" fill="#67e8f9" />
        <circle cx="56" cy="26" r="3" fill="#67e8f9" />

        <path d="M45 14 L37 5 M55 14 L63 5" />
        <circle cx="50" cy="51" r="5" fill="#22d3ee" />
      </g>
    </svg>
  );
}

function NeonFirefly() {
  return (
    <svg viewBox="0 0 100 100" fill="none">
      <defs>
        <radialGradient id="firefly-glow">
          <stop stopColor="#a5f3fc" />
          <stop offset="1" stopColor="#06b6d4" stopOpacity="0" />
        </radialGradient>
      </defs>

      <circle cx="50" cy="58" r="34" fill="url(#firefly-glow)" />

      <g stroke="#67e8f9" strokeWidth="2.5" strokeLinecap="round">
        <path d="M44 37 Q22 7 14 31 Q17 48 44 46" fill="#164e63" />
        <path d="M56 37 Q78 7 86 31 Q83 48 56 46" fill="#164e63" />

        <path d="M44 40 L30 22 M56 40 L70 22" />
        <path d="M43 54 L25 65 M57 54 L75 65" />
        <path d="M43 60 L30 78 M57 60 L70 78" />

        <ellipse cx="50" cy="51" rx="11" ry="17" fill="#083344" />
        <circle cx="50" cy="72" r="11" fill="#22d3ee" stroke="none" />

        <path d="M45 35 L38 25 M55 35 L62 25" />
        <circle cx="46" cy="49" r="2" fill="#a5f3fc" />
        <circle cx="54" cy="49" r="2" fill="#a5f3fc" />
      </g>
    </svg>
  );
}

function CyberBeetle() {
  return (
    <svg viewBox="0 0 100 100" fill="none">
      <g stroke="#22d3ee" strokeWidth="2.5" strokeLinecap="round">
        <path d="M38 45 L19 31 L12 40" />
        <path d="M35 55 L14 56 L9 68" />
        <path d="M39 65 L23 80 L15 80" />

        <path d="M62 45 L81 31 L88 40" />
        <path d="M65 55 L86 56 L91 68" />
        <path d="M61 65 L77 80 L85 80" />

        <path d="M44 27 Q34 13 25 20" />
        <path d="M56 27 Q66 13 75 20" />

        <ellipse cx="50" cy="54" rx="21" ry="29" fill="#083344" />
        <path d="M50 26 V81" strokeWidth="1.5" />

        <path d="M32 39 Q50 25 68 39" />
        <path d="M34 63 Q50 75 66 63" />

        <circle cx="43" cy="32" r="3" fill="#67e8f9" />
        <circle cx="57" cy="32" r="3" fill="#67e8f9" />
        <circle cx="50" cy="52" r="5" fill="#22d3ee" />
      </g>
    </svg>
  );
}

export default function CrawlingCreatures() {
  return (
    <div className="creatures-layer" aria-hidden="true">

      <div className="creature cyber-spider">
      <CyberSpider />
      </div>

    <div className="creature cyber-spider-two">
    <CyberSpider />
    </div>

    <div className="creature neon-firefly">
    <NeonFirefly />
     </div>

    <div className="creature neon-firefly-two">
    <NeonFirefly />
    </div>

    <div className="creature cyber-beetle">
    <CyberBeetle />
    </div>

    </div>
  );
}
