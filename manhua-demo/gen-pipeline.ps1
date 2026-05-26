# ComfyUI 批量出图 + 配音合成管线
# 用法: 先确保ComfyUI在运行 (http://127.0.0.1:8188)

param(
    [string]$SceneFile = "C:\Users\15978\.openclaw\workspace\manhua-demo\final-script-and-storyboard.md",
    [string]$Model = "GhostMix_V20",  # Counterfeit / GhostMix
    [string]$OutputDir = "C:\Users\15978\.openclaw\workspace\manhua-demo\output"
)

$ErrorActionPreference = "Stop"
$API = "http://127.0.0.1:8188"
$ComfyDir = "E:\视频\ComfyUI-aki-v1.6\ComfyUI"

function Queue-Prompt($workflow) {
    $body = $workflow | ConvertTo-Json -Depth 10
    $r = Invoke-RestMethod -Uri "$API/prompt" -Method Post -Body $body -ContentType "application/json"
    return $r.prompt_id
}

function Wait-Prompt($promptId) {
    $maxWait = 300
    for ($i = 0; $i -lt $maxWait; $i++) {
        Start-Sleep -Seconds 2
        try {
            $h = Invoke-RestMethod -Uri "$API/history/$promptId" -UseBasicParsing
            if ($h.$promptId) {
                return $h.$promptId
            }
        } catch {}
        if ($i % 10 -eq 0) { Write-Host "  等待中... ($i秒)" }
    }
    throw "超时"
}

function Get-Image($filename, $subfolder, $type) {
    $params = @{filename=$filename; subfolder=$subfolder; type=$type}
    $url = "$API/view?" + ($params.GetEnumerator() | ForEach-Object { "$($_.Key)=$([uri]::EscapeDataString($_.Value))" }) -join "&"
    return (Invoke-WebRequest -Uri $url -UseBasicParsing).Content
}

function New-Workflow($ckpt, $promptText, $negativeText, $seed, $width, $height) {
    return @{
        "3" = @{
            class_type = "KSampler"
            inputs = @{
                seed = $seed
                steps = 30
                cfg = 7.0
                sampler_name = "euler"
                scheduler = "normal"
                denoise = 1.0
                model = @("4", 0)
                positive = @("6", 0)
                negative = @("7", 0)
                latent_image = @("5", 0)
            }
        }
        "4" = @{
            class_type = "CheckpointLoaderSimple"
            inputs = @{ ckpt_name = $ckpt }
        }
        "5" = @{
            class_type = "EmptyLatentImage"
            inputs = @{ width = $width; height = $height; batch_size = 1 }
        }
        "6" = @{
            class_type = "CLIPTextEncode"
            inputs = @{ text = $promptText; clip = @("4", 1) }
        }
        "7" = @{
            class_type = "CLIPTextEncode"
            inputs = @{ 
                text = "nsfw, lowres, bad anatomy, bad hands, text, error, extra digit, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry"
                clip = @("4", 1) 
            }
        }
        "8" = @{
            class_type = "VAEDecode"
            inputs = @{ samples = @("3", 0); vae = @("4", 2) }
        }
        "9" = @{
            class_type = "SaveImage"
            inputs = @{ filename_prefix = "gen_ep"; images = @("8", 0) }
        }
    }
}

# ====== 主流程 ======
Write-Host "=== 漫剧批量出图管线 ==="
Write-Host "模型: $Model | 输出: $OutputDir"

if (-not (Test-Path $OutputDir)) { New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null }

# 定义5集的关键画面提示词（简化版，从分镜提取）
$scenes = @(
    @{ep=1; seq=1; prompt="masterpiece, best quality, ancient chinese cultivation, a young man in blue robes standing on a stone martial stage, wind blowing, spiritual power surging around him, epic lighting, detailed face, 3D anime style, like A Will Eternal"; seed=10001},
    @{ep=1; seq=2; prompt="masterpiece, best quality, cultivation martial competition, four opponents surrounding a young cultivator, dramatic fighting scene, spiritual energy explosions, dynamic pose, 3D anime style, epic atmosphere"; seed=10002},
    @{ep=2; seq=1; prompt="masterpiece, best quality, a silver-robed young man with cyan dragon spirit manifestation behind him, floating in the air, ancient martial stage background, divine aura, glowing eyes, 3D anime style, powerful presence"; seed=20001},
    @{ep=2; seq=2; prompt="masterpiece, best quality, two cultivators fighting mid-air, dragon energy vs sword power, explosion of spiritual light, dramatic clash, martial competition, 3D anime style, dynamic action shot"; seed=20002},
    @{ep=3; seq=1; prompt="masterpiece, best quality, sect elder with profound aura, white robes, standing on high platform, overlooking martial stage, ancient chinese temple background, wise expression, detailed face, 3D anime style"; seed=30001},
    @{ep=3; seq=2; prompt="masterpiece, best quality, close-up of young cultivator's face, determination in eyes, blue robes torn from battle, sweating, bruises, but standing strong, dramatic lighting, 3D anime style"; seed=30002},
    @{ep=4; seq=1; prompt="masterpiece, best quality, a Jade-haired young master in luxurious robes, surrounded by followers, arrogant expression, walking into martial competition arena, ancient chinese setting, 3D anime style"; seed=40001},
    @{ep=4; seq=2; prompt="masterpiece, best quality, night scene, campfire, cultivators resting after competition, moonlight, ancient chinese tents, spiritual lights floating, peaceful atmosphere, 3D anime style"; seed=40002},
    @{ep=5; seq=1; prompt="masterpiece, best quality, young cultivator touching ancient testing stone, golden light erupting from stone, crowd gasping, shocked faces, martial competition finale, dramatic moment, 3D anime style"; seed=50001},
    @{ep=5; seq=2; prompt="masterpiece, best quality, final shot from bird's eye view, martial stage with all cultivators, sunrise over sect mountains, epic ending scene, 3D anime style, cinematic composition, glorious atmosphere, like martial peak"; seed=50002}
)

Write-Host "`n开始批量出图 ($($scenes.Count) 张)..."
$results = @()

$totalStart = Get-Date

for ($i = 0; $i -lt $scenes.Count; $i++) {
    $s = $scenes[$i]
    $seed = $s.seed
    Write-Host "`n[$($i+1)/$($scenes.Count)] EP$($s.ep)-$($s.seq) | seed=$seed"
    
    $wf = New-Workflow -ckpt "$Model.safetensors" -promptText $s.prompt -negativeText "" -seed $seed -width 768 -height 1344
    $wf["9"].inputs.filename_prefix = "ep$($s.ep)_seq$($s.seq)"
    
    try {
        $start = Get-Date
        $pid = Queue-Prompt $wf
        Write-Host "  提交成功: $pid"
        
        $result = Wait-Prompt $pid
        $elapsed = [math]::Round(((Get-Date) - $start).TotalSeconds, 1)
        
        $images = $result.outputs.PSObject.Properties.Value.images
        foreach ($img in $images) {
            $imgData = Get-Image $img.filename $img.subfolder $img.type
            $savePath = Join-Path $OutputDir "ep$($s.ep)_seq$($s.seq)_$($img.filename)"
            [System.IO.File]::WriteAllBytes($savePath, $imgData)
            Write-Host "  ✅ 已保存 ($elapsed秒): $($img.filename)"
            $results += $savePath
        }
    } catch {
        Write-Host "  ❌ 失败: $_"
    }
    
    # 每张图间隔几秒给GPU喘口气
    if ($i -lt $scenes.Count - 1) { Start-Sleep -Seconds 3 }
}

$totalElapsed = [math]::Round(((Get-Date) - $totalStart).TotalMinutes, 1)
Write-Host "`n=== 完成! ==="
Write-Host "生成: $($results.Count) 张 | 总耗时: $totalElapsed 分钟"
Write-Host "输出目录: $OutputDir"
