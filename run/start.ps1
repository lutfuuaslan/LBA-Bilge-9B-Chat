# Picks a GGUF for this GPU, downloads it once and starts llama-server on http://localhost:8080
# Usage:  .\start.ps1            (automatic)
#         .\start.ps1 -Type Q8_0 (choose the file yourself)
# Needs:  llama-server on PATH (llama.cpp b13267 or newer) and the hf CLI (pip install -U huggingface_hub)
param([string]$Type = "", [int]$Context = 8192, [string]$Dir = "$PSScriptRoot\models")
$ErrorActionPreference = "Stop"
$Repo = "lutfuaslan/LBA-Bilge-9B-Chat"

foreach ($tool in "llama-server", "hf") {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { throw "$tool not found on PATH" }
}

if (-not $Type) {
    $mib = 0
    if (Get-Command nvidia-smi -ErrorAction SilentlyContinue) {
        try { $out = nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | Select-Object -First 1; [void][int]::TryParse("$out".Trim(), [ref]$mib) } catch { $mib = 0 }
    }
    # file size plus room for an 8K context
    $Type = if ($mib -ge 12000) { "Q8_0" } elseif ($mib -ge 7500) { "Q4_K_M" } elseif ($mib -ge 6000) { "IQ4_XS" } else { "Q4_K_M" }
    $where = if ($mib) { "$mib MiB GPU memory" } else { "no NVIDIA GPU detected" }
    Write-Host "$where -> $Type"
}

$file = "LBA-Bilge-9B-Chat-$Type.gguf"
if (-not (Test-Path "$Dir\$file")) {
    hf download $Repo $file --local-dir $Dir
    if ($LASTEXITCODE) { throw "download failed: $file" }
}
llama-server -m "$Dir\$file" -c $Context --temp 0.7 --top-p 0.9 --port 8080
