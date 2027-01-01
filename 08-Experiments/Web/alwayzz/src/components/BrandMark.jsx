export function BrandSymbol({ size = 28, className = '' }) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width={size}
      height={size}
      viewBox="0 0 120 120"
      className={className}
      aria-hidden="true"
    >
      <g fill="currentColor">
        <path d="M17 94C18 68 32 57 55 50C76 44 86 38 87 23C88 13 104 14 104 25C103 50 87 62 63 69C43 75 34 81 33 97C32 108 16 106 17 94Z" />
        <circle cx="25" cy="24" r="9" />
        <path
          d="M42.020 93.446C43.878 84.828 48.565 82.205 65.442 77.142C85.806 71.203 103.224 60.640 109.718 41.197"
          fill="none"
          stroke="currentColor"
          strokeWidth="5"
          strokeLinecap="round"
        />
      </g>
    </svg>
  )
}
