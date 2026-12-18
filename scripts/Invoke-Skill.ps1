<#
.SYNOPSIS
PowerShell runner for standalone skill repository res-regulatory-policy-impact-brief.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/res-regulatory-policy-impact-brief'
)

$ErrorActionPreference = 'Stop'
$SkillId = '468'
$SkillSlug = 'res-regulatory-policy-impact-brief'
$RepoUrl = 'https://github.com/vbc-official/res-regulatory-policy-impact-brief.git'

$RequiredInputs = @(
    @{ Field = 'Regulation or Policy Text'; Detail = 'Name, jurisdiction, version/status (draft vs. enacted), and relevant text or official summary.' },
    @{ Field = 'Organization & Product Profile'; Detail = 'Business model, user geographies, data types processed, and company size/revenue.' },
    @{ Field = 'Target Audience'; Detail = 'Leadership, product/engineering, legal/compliance prep, or customer-facing teams.' },
    @{ Field = 'Timeline Horizon'; Detail = 'Current date relative to effective dates, grace periods, and phased enforcement milestones.' }
)
$Checklist = @(
    'Applicability & threshold determination summary.',
    'Article-cited obligation matrix mapped to internal systems and gap severity.',
    'Phased timeline with statutory deadlines and internal milestones.',
    'Executive risk brief flagging open legal ambiguities for counsel review.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Analyzing New Laws and Regulatory Proposals for Operational Impact'
            Category = 'Research, Learning & Critical Thinking'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
