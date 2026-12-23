<#
.SYNOPSIS
    Instalador Windows PowerShell de stvn_created_skills para Google Antigravity y agentes compatibles.

.EXAMPLE
    .\install.ps1 -Interactive
    .\install.ps1 -All
    .\install.ps1 -Pack video
    .\install.ps1 -Category motion-graphics-styles
    .\install.ps1 -Skill steven-oauth-verifier
    .\install.ps1 -Target ".\.agents\skills"
#>
param(
    [switch]$Interactive,
    [switch]$All,
    [ValidateSet("", "design", "video", "crm", "photo", "tools", "all")]
    [string]$Pack = "",
    [ValidateSet("", "crm-and-saas", "cloud-deploy-and-security", "ui-ux-and-design", "tools", "creative-agency-video", "video-editing", "motion-graphics-styles", "affinity-photo")]
    [string]$Category = "",
    [string]$Skill = "",
    [string]$Target = "$env:USERPROFILE\.gemini\config\skills",
    [switch]$List
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Categories = @(
    "crm-and-saas",
    "cloud-deploy-and-security",
    "ui-ux-and-design",
    "tools",
    "creative-agency-video",
    "video-editing",
    "motion-graphics-styles",
    "affinity-photo"
)

if ($List) {
    foreach ($cat in $Categories) {
        $catDir = Join-Path $RepoRoot $cat
        if (Test-Path $catDir) {
            Write-Host "[$cat]"
            Get-ChildItem -Path $catDir -Directory | Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") } | ForEach-Object {
                Write-Host "  - $($_.Name)"
            }
        }
    }
    exit 0
}

$script:Count = 0

function Install-OneSkill([string]$SourceDir) {
    $name = Split-Path -Leaf $SourceDir
    $destDir = Join-Path $Target $name
    if (Test-Path $destDir) {
        Remove-Item -Recurse -Force $destDir
    }
    Copy-Item -Recurse -Force $SourceDir $destDir
    Write-Host "  [copy] $name -> $destDir"
}

function Install-Categories([string[]]$SelectedCats) {
    New-Item -ItemType Directory -Force -Path $Target | Out-Null
    Write-Host "Instalando skills en $Target..."
    foreach ($cat in $SelectedCats) {
        $catDir = Join-Path $RepoRoot $cat
        if (-not (Test-Path $catDir)) { continue }
        Write-Host "==> $cat"
        Get-ChildItem -Path $catDir -Directory | Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") } | ForEach-Object {
            Install-OneSkill $_.FullName
            $script:Count++
        }
    }
}

function Ask-YesNo([string]$Prompt) {
    $ans = Read-Host "$Prompt [s/N]"
    return ($ans -match "^[SsYy]$")
}

if ($Interactive) {
    Write-Host "======================================================================"
    Write-Host "  stvn_created_skills — Asistente Interactivo de Instalación"
    Write-Host "======================================================================"
    Write-Host ""
    Write-Host "Carpeta destino actual: $Target"
    $customTarget = Read-Host "Presiona Enter para mantenerla o escribe otra ruta"
    if ($customTarget) { $Target = $customTarget }

    Write-Host ""
    Write-Host "¿Qué paquetes quieres instalar? (separados por coma, ej: 1,2):"
    Write-Host "  1) Diseño UI/UX & Frontend            (ui-ux-and-design: 9 skills)"
    Write-Host "  2) Video, Motion Graphics & Audio     (creative-agency-video + video-editing + motion-graphics-styles: 51 skills)"
    Write-Host "  3) CRM Omnicanal, SaaS & Cloud        (crm-and-saas + cloud-deploy-and-security: 12 skills)"
    Write-Host "  4) Fotografía & Color en Affinity MCP (affinity-photo: 14 skills)"
    Write-Host "  5) Herramientas, Meta-Skills & ADB    (tools: 4 skills)"
    Write-Host "  6) Todo el ecosistema completo        (todas las 8 categorías: 90 skills)"
    $choices = Read-Host "Selección [6]"
    if (-not $choices) { $choices = "6" }

    $selectedSet = New-Object System.Collections.Generic.List[string]
    $wantDesign = $false
    $wantVideo = $false

    foreach ($rawPart in ($choices -split ",")) {
        $part = $rawPart.Trim()
        switch ($part) {
            "1" { if (-not $selectedSet.Contains("ui-ux-and-design")) { $selectedSet.Add("ui-ux-and-design") }; $wantDesign = $true }
            "2" {
                foreach ($c in @("creative-agency-video", "video-editing", "motion-graphics-styles")) {
                    if (-not $selectedSet.Contains($c)) { $selectedSet.Add($c) }
                }
                $wantVideo = $true
            }
            "3" {
                foreach ($c in @("crm-and-saas", "cloud-deploy-and-security")) {
                    if (-not $selectedSet.Contains($c)) { $selectedSet.Add($c) }
                }
            }
            "4" { if (-not $selectedSet.Contains("affinity-photo")) { $selectedSet.Add("affinity-photo") } }
            "5" { if (-not $selectedSet.Contains("tools")) { $selectedSet.Add("tools") } }
            "6" {
                foreach ($c in $Categories) {
                    if (-not $selectedSet.Contains($c)) { $selectedSet.Add($c) }
                }
                $wantDesign = $true
                $wantVideo = $true
            }
            default { Write-Warning "Opción desconocida '$part', omitida." }
        }
    }

    if ($selectedSet.Count -eq 0) {
        throw "No se seleccionó ninguna categoría válida."
    }

    Install-Categories $selectedSet.ToArray()

    Write-Host ""
    Write-Host "=== Packs Externos Opcionales ==="
    if ($wantDesign) {
        if (Ask-YesNo "¿Instalar Taste Skill (Leonxlnx/taste-skill — 13 skills)?") {
            npx -y skills add Leonxlnx/taste-skill -y
        }
        if (Ask-YesNo "¿Instalar Emil Kowalski Animations (emilkowalski/skills — 13 skills)?") {
            npx -y skills add emilkowalski/skills -y
        }
        if (Ask-YesNo "¿Instalar Unslop (heydamir/unslop)?") {
            $tmpDir = Join-Path $env:TEMP ("unslop-" + [guid]::NewGuid().ToString("N"))
            git clone --depth 1 https://github.com/heydamir/unslop.git $tmpDir
            $destUnslop = Join-Path $Target "unslop"
            if (Test-Path $destUnslop) { Remove-Item -Recurse -Force $destUnslop }
            Remove-Item -Recurse -Force (Join-Path $tmpDir ".git") -ErrorAction SilentlyContinue
            Copy-Item -Recurse -Force $tmpDir $destUnslop
            Remove-Item -Recurse -Force $tmpDir -ErrorAction SilentlyContinue
            Write-Host "  [ext] unslop -> $destUnslop"
        }
    }
    if ($wantVideo) {
        if (Ask-YesNo "¿Actualizar HyperFrames oficial (npx hyperframes skills update)?") {
            npx -y hyperframes skills update
        }
        if (Ask-YesNo "¿Instalar Remotion Agent Skills (remotion-dev/skills)?") {
            npx -y skills add remotion-dev/skills -y
        }
        $audioInstaller = Join-Path $Target "video_edit_sound_effects\scripts\install_audio_stack.py"
        if (Test-Path $audioInstaller) {
            if (Ask-YesNo "¿Instalar Audio Stack Pro (Openverse + Clipwing real-sfx + earshot)?") {
                python $audioInstaller --all
            }
        }
    }

    Write-Host ""
    Write-Host "Listo: $script:Count skill(s) del repositorio instaladas en $Target."
    Write-Host "Consulta EXTERNAL_ECOSYSTEM.md y GLOBAL_SKILLS_DIRECTORY.md para gstack y Plugins recomendados (EGM, Affinity, UI/UX Pro Max, Canva, Firebase, Flutter)."
    exit 0
}

New-Item -ItemType Directory -Force -Path $Target | Out-Null

if ($Skill) {
    $found = $null
    foreach ($cat in $Categories) {
        $candidate = Join-Path (Join-Path $RepoRoot $cat) $Skill
        if (Test-Path (Join-Path $candidate "SKILL.md")) {
            $found = $candidate
            break
        }
    }
    if (-not $found) {
        throw "No se encontró la skill '$Skill'."
    }
    Write-Host "Instalando skill '$Skill' en $Target..."
    Install-OneSkill $found
    $script:Count = 1
} elseif ($Pack) {
    $packCats = switch ($Pack) {
        "design" { @("ui-ux-and-design") }
        "video"  { @("creative-agency-video", "video-editing", "motion-graphics-styles") }
        "crm"    { @("crm-and-saas", "cloud-deploy-and-security") }
        "photo"  { @("affinity-photo") }
        "tools"  { @("tools") }
        "all"    { $Categories }
    }
    Install-Categories $packCats
} else {
    $selected = if ($Category) { @($Category) } else { $Categories }
    Install-Categories $selected
}

Write-Host ""
Write-Host "Listo: $script:Count skill(s) instaladas en $Target."
