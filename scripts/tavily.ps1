param([string]$q, [int]$n=5)

$apiKey = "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"
$script = "$env:USERPROFILE\.openclaw\workspace\skills\tavily\scripts\tavily_search.py"

python $script $q --max-results $n --api-key $apiKey 2>&1
