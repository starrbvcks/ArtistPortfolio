param(
    [string]$ImageDir = "static/gallery/images"
)

Add-Type -AssemblyName System.Drawing

function Get-JpegCodec {
    [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() |
        Where-Object { $_.MimeType -eq "image/jpeg" } |
        Select-Object -First 1
}

function Save-Jpeg {
    param(
        [System.Drawing.Bitmap]$Bitmap,
        [string]$Path,
        [long]$Quality = 94
    )

    $encoder = Get-JpegCodec
    $params = New-Object System.Drawing.Imaging.EncoderParameters 1
    $params.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), $Quality
    $Bitmap.Save($Path, $encoder, $params)
}

function Resize-Bitmap {
    param(
        [System.Drawing.Bitmap]$Source,
        [double]$Scale = 1.45,
        [int]$MaxEdge = 1600
    )

    $fitScale = [Math]::Min($Scale, [Math]::Min($MaxEdge / $Source.Width, $MaxEdge / $Source.Height))
    $width = [Math]::Max(1, [int][Math]::Round($Source.Width * $fitScale))
    $height = [Math]::Max(1, [int][Math]::Round($Source.Height * $fitScale))
    $target = New-Object System.Drawing.Bitmap $width, $height
    $target.SetResolution(96, 96)

    $graphics = [System.Drawing.Graphics]::FromImage($target)
    $graphics.CompositingQuality = [System.Drawing.Drawing2D.CompositingQuality]::HighQuality
    $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    $graphics.DrawImage($Source, 0, 0, $width, $height)
    $graphics.Dispose()

    return $target
}

function Enhance-Bitmap {
    param(
        [System.Drawing.Bitmap]$Source
    )

    $width = $Source.Width
    $height = $Source.Height
    $target = New-Object System.Drawing.Bitmap $width, $height
    $target.SetResolution(96, 96)

    for ($y = 0; $y -lt $height; $y++) {
        for ($x = 0; $x -lt $width; $x++) {
            $center = $Source.GetPixel($x, $y)

            if ($x -eq 0 -or $y -eq 0 -or $x -eq ($width - 1) -or $y -eq ($height - 1)) {
                $target.SetPixel($x, $y, $center)
                continue
            }

            $left = $Source.GetPixel($x - 1, $y)
            $right = $Source.GetPixel($x + 1, $y)
            $top = $Source.GetPixel($x, $y - 1)
            $bottom = $Source.GetPixel($x, $y + 1)

            $r = [Math]::Min(255, [Math]::Max(0, (5 * $center.R) - $left.R - $right.R - $top.R - $bottom.R))
            $g = [Math]::Min(255, [Math]::Max(0, (5 * $center.G) - $left.G - $right.G - $top.G - $bottom.G))
            $b = [Math]::Min(255, [Math]::Max(0, (5 * $center.B) - $left.B - $right.B - $top.B - $bottom.B))

            $r = [Math]::Min(255, [Math]::Max(0, (($r - 128) * 1.04) + 128 + 2))
            $g = [Math]::Min(255, [Math]::Max(0, (($g - 128) * 1.04) + 128 + 2))
            $b = [Math]::Min(255, [Math]::Max(0, (($b - 128) * 1.04) + 128 + 2))

            $target.SetPixel($x, $y, [System.Drawing.Color]::FromArgb($center.A, [int]$r, [int]$g, [int]$b))
        }
    }

    return $target
}

$files = @(
    "artist-studio.jpg",
    "artist-table.jpg",
    "blue-house.jpg",
    "forest-cabin.jpg",
    "stargirl.jpg",
    "blue-door.jpg",
    "quiet-road.jpg"
)

foreach ($file in $files) {
    $inputPath = Join-Path $ImageDir $file
    $outputPath = Join-Path $ImageDir ($file -replace "\.jpg$", "-enhanced.jpg")

    $source = [System.Drawing.Bitmap]::FromFile($inputPath)
    $resized = Resize-Bitmap -Source $source
    $enhanced = Enhance-Bitmap -Source $resized

    Save-Jpeg -Bitmap $enhanced -Path $outputPath
    Write-Output "$file -> $([IO.Path]::GetFileName($outputPath)) $($source.Width)x$($source.Height) to $($enhanced.Width)x$($enhanced.Height)"

    $enhanced.Dispose()
    $resized.Dispose()
    $source.Dispose()
}
