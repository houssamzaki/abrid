Add-Type -AssemblyName PresentationCore,WindowsBase,PresentationFramework
$culture=[Globalization.CultureInfo]::InvariantCulture
$root=(Resolve-Path (Join-Path $PSScriptRoot '..\River-Bend')).Path
function brushFor($c) {
 if (!$c -or $c -eq 'none') { return $null }
 return [Windows.Media.BrushConverter]::new().ConvertFromString($c)
}
function drawNode($node,$dc,$fill,$color) {
 if ($node.color) { $color=$node.color }
 if ($node.fill) { $fill=$node.fill }
 if ($fill -eq 'currentColor') { $fill=$color }
 $dc.PushOpacity(1)
 if ($node.transform) {
  $tg=[Windows.Media.TransformGroup]::new()
  $matches=[regex]::Matches($node.transform,'(translate|scale)\(([^)]+)\)')
  for ($i=$matches.Count-1;$i -ge 0;$i--) {
   $v=$matches[$i].Groups[2].Value -split '[ ,]+'
   if ($matches[$i].Groups[1].Value -eq 'translate') { $t=[Windows.Media.TranslateTransform]::new([double]$v[0],$(if($v.Count -gt 1){[double]$v[1]}else{0})) }
   else { $t=[Windows.Media.ScaleTransform]::new([double]$v[0],$(if($v.Count -gt 1){[double]$v[1]}else{[double]$v[0]})) }
   $tg.Children.Add($t)
  }
  $dc.PushTransform($tg)
 }
 $b=brushFor $fill
 $pen=$null
 $stroke=$node.stroke
 if ($stroke -eq 'currentColor') {$stroke=$color}
 if ($stroke -and $stroke -ne 'none') {
  $pen=[Windows.Media.Pen]::new((brushFor $stroke),$(if($node.'stroke-width'){[double]$node.'stroke-width'}else{1}))
  if ($node.'stroke-linecap' -eq 'round') {$pen.StartLineCap='Round';$pen.EndLineCap='Round'}
 }
 switch ($node.LocalName) {
  'path' { $dc.DrawGeometry($b,$pen,[Windows.Media.Geometry]::Parse($node.d)) }
  'circle' { $dc.DrawEllipse($b,$pen,[Windows.Point]::new([double]$node.cx,[double]$node.cy),[double]$node.r,[double]$node.r) }
  'rect' { $dc.DrawRoundedRectangle($b,$pen,[Windows.Rect]::new([double]$node.x,[double]$node.y,[double]$node.width,[double]$node.height),[double]$node.rx,[double]$node.rx) }
  'text' {
   $fw=if($node.'font-weight' -eq '700'){[Windows.FontWeights]::Bold}else{[Windows.FontWeights]::Normal}
   $ft=[Windows.Media.FormattedText]::new($node.InnerText,$culture,[Windows.FlowDirection]::LeftToRight,[Windows.Media.Typeface]::new([Windows.Media.FontFamily]::new('Arial'),[Windows.FontStyles]::Normal,$fw,[Windows.FontStretches]::Normal),[double]$node.'font-size',$b,1.0)
   $dc.DrawText($ft,[Windows.Point]::new([double]$node.x,([double]$node.y-$ft.Baseline)))
  }
  default {foreach($child in $node.ChildNodes){if($child -is [Xml.XmlElement]){drawNode $child $dc $fill $color}}}
 }
 if($node.transform){$dc.Pop()}
 $dc.Pop()
}
Get-ChildItem $root -Filter *.svg -Recurse | ForEach-Object {
 $src=$_; if ($src.BaseName -ne 'application-mockups') { return }; [xml]$doc=Get-Content $src.FullName -Raw -Encoding UTF8
 $w=[int]$doc.DocumentElement.width; $h=[int]$doc.DocumentElement.height
 $scale=if($src.DirectoryName -eq $root){1}else{4}
 $visual=[Windows.Media.DrawingVisual]::new()
 $dc=$visual.RenderOpen()
 $dc.PushTransform([Windows.Media.ScaleTransform]::new($scale,$scale))
 drawNode $doc.DocumentElement $dc 'black' 'black'
 $dc.Pop();$dc.Close()
 $bmp=[Windows.Media.Imaging.RenderTargetBitmap]::new(($w*$scale),($h*$scale),96,96,[Windows.Media.PixelFormats]::Pbgra32)
 $bmp.Render($visual)
 $dest=if($src.DirectoryName -eq $root){[IO.Path]::ChangeExtension($src.FullName,'.png')}else{Join-Path $root ('png/'+$src.Directory.Name+'/'+$src.BaseName+'.png')}
 [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($dest)) | Out-Null
 $enc=[Windows.Media.Imaging.PngBitmapEncoder]::new();$enc.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($bmp))
 $stream=[IO.File]::Create($dest);try{$enc.Save($stream)}finally{$stream.Dispose()}
}



