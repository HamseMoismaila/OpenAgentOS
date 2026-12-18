param(
    [Parameter(Position=0)]
    [ValidateSet("help", "clean", "validate", "audit", "eval-agents", "distill", "health")]
    [string]$Command = "help"
)

$currentDir = Get-Location

switch ($Command) {
    "validate" {
        python "$currentDir/System/scripts/validate_vault.py"
    }
    "audit" {
        python "$currentDir/System/scripts/measure_tokens.py"
    }
    "eval-agents" {
        python "$currentDir/Eval-Harness/evaluation/run_evals.py"
    }
    "distill" {
        python "$currentDir/System/scripts/distill_reflections.py"
    }
    "health" {
        python "$currentDir/System/scripts/brain_memory_mcp.py" --cli health
    }
    "clean" {
        Get-ChildItem -Path $currentDir -Recurse -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
        Get-ChildItem -Path $currentDir -Recurse -Directory -Filter ".pytest_cache" -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
        if (Test-Path "$currentDir/Eval-Harness/evaluation/latest_trajectories.json") {
            Remove-Item "$currentDir/Eval-Harness/evaluation/latest_trajectories.json" -Force
        }
        Write-Host "OpenAgentOS workspace cleaned." -ForegroundColor Green
    }
    "help" {
        Write-Host "OpenAgentOS Commands:" -ForegroundColor Cyan
        Write-Host "  .\make.ps1 validate      - Validate Brain vault structure & token budget"
        Write-Host "  .\make.ps1 audit         - Audit token usage across layers"
        Write-Host "  .\make.ps1 eval-agents   - Run Eval-Harness trajectory & guardrail evals"
        Write-Host "  .\make.ps1 distill       - Distill agent_reflections.md into Skill & ADR candidates"
        Write-Host "  .\make.ps1 health        - Check Brain vault inbox, orphan, and stale notes"
        Write-Host "  .\make.ps1 clean         - Purge Python caches & generated eval traces"
    }
}
