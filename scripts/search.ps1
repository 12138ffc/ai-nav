param([string]$q, [int]$n=5)
$wc = New-Object System.Net.WebClient
$wc.Headers.Add("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64)")
$html = $wc.DownloadString("https://html.duckduckgo.com/html/?q=$([uri]::EscapeDataString($q))")
$matches = [regex]::Matches($html, '<a[^>]*class="result__a"[^>]*href="([^"]*)"[^>]*>([^<]*)<')
$i = 0
$matches | ForEach-Object {
  $i++
  if ($i -gt $n) { return }
  $url = [System.Net.WebUtility]::UrlDecode(($_).Groups[1].Value -replace '^//duckduckgo.com/l/\?uddg=','' -replace '&.*$','')
  $title = ($_).Groups[2].Value
  Write-Host "$i. $title"
  Write-Host "   $url"
}
