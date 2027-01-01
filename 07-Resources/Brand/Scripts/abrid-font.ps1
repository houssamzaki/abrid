Add-Type -AssemblyName PresentationCore,WindowsBase,PresentationFramework
foreach ($weight in 'Regular','Medium','Bold') {
$font = [System.Windows.Media.GlyphTypeface]::new([Uri]"C:/Users/Houssam/Downloads/Najma-212/Najma-212-v1.2.2/Fonts/Static/Najma212-$weight.ttf")
$culture = [Globalization.CultureInfo]::InvariantCulture
$x = 0.0
$paths = foreach ($ch in 'Abrid'.ToCharArray()) {
    $gid = $font.CharacterToGlyphMap[[int]$ch]
    $run = [System.Windows.Media.GlyphRun]::new($font, 0, $false, 100.0, [UInt16[]]@($gid), [System.Windows.Point]::new(0,0), [double[]]@(100*$font.AdvanceWidths[$gid]), $null, $null, $null, $null, $null, $null)
    $geo = $run.BuildGeometry()
    $geo = [System.Windows.Media.PathGeometry]::CreateFromGeometry($geo)
    $d = $geo.ToString($culture) -replace '^F[01]\s*',''
    @{char=[string]$ch; x=$x; advance=100*$font.AdvanceWidths[$gid]; d=$d}
    $x += 100*$font.AdvanceWidths[$gid]
}
$paths | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 "abrid-font-$weight.json"
}


