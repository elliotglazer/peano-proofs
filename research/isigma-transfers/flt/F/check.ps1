# Exact arithmetic for the fixed-index margins of the FLT manuscript.
# Run in PowerShell 7 with & ./F/check.ps1 from the paper directory.
# No file inputs or network calls. The case constants are all below.
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-SeventhPartialSum {
    param([bigint]$Numerator, [bigint]$Denominator)
    if ($Denominator -le 0) { throw 'A positive denominator is required' }
    $scaled = [bigint]0
    $coefficients = 5040,5040,2520,840,210,42,7,1
    for ($i = 0; $i -le 7; $i++) {
        $scaled += [bigint]$coefficients[$i] * [bigint]::Pow($Numerator,$i) * [bigint]::Pow($Denominator,7-$i)
    }
    [pscustomobject]@{
        N = $scaled
        D = [bigint]5040 * [bigint]::Pow($Denominator,7)
    }
}

function Confirm-PositiveDifference {
    param([string]$Name, [bigint]$Value)
    if ($Value -le 0) { throw "Nonpositive difference at $Name" }
    "$Name  $Value"
}

"PowerShell $($PSVersionTable.PSVersion)"
'Positive differences after clearing denominators'
$a = Get-SeventhPartialSum 11 10
$b = Get-SeventhPartialSum 7 4
$c = Get-SeventhPartialSum 1 6
$d = Get-SeventhPartialSum 47 25
$e = Get-SeventhPartialSum 7 10
$f = Get-SeventhPartialSum 69 100
Confirm-PositiveDifference 'log3' ($a.N-3*$a.D)
Confirm-PositiveDifference 'exp(-7/4)' (174*$b.N-1000*$b.D)
Confirm-PositiveDifference 'log-tail' ($c.N*$d.N-$c.D*$d.N-$d.D*$c.N)
Confirm-PositiveDifference 'log2-upper' ($e.N-2*$e.D)
Confirm-PositiveDifference 'log2-lower' (800*(2*$f.D-$f.N)-2*[bigint]::Pow(69,8))

$s = [bigint]::Pow(2,12)
$tau = 600*$s*$s
$cDer = 3*$s*(3*$s+1)
Confirm-PositiveDifference 'harmonic' (75*($s-1)-74*$s)
Confirm-PositiveDifference 'weight' ((268-175-50+56)*1000*$tau-3*174*188*$tau-4*100000-3*174*6*100)
Confirm-PositiveDifference 'derivative' (47*$tau-3000*$cDer)
Confirm-PositiveDifference 'contact' ((12*690+1750)*$s-216000-3*47*$s-3*2710*$s)
Confirm-PositiveDifference 'elimination' ($s*$s-(2*$s+1)*(3+5*12))
$logR = 80+6*12
$logB = 24+6*$logR
if ($logR+$logB+6 -ne 168*3+590) { throw 'Mismatch in the cutoff exponent' }
"Cutoff exponent  $($logR+$logB+6)"

# Invalid variants replace a strict inequality by equality and lower the
# proposed 0.174 bound to 0.173. Either one must be rejected.
foreach ($bad in @([bigint]0,(173*$b.N-1000*$b.D))) {
    $rejected = $false
    try { Confirm-PositiveDifference 'negative-control' $bad | Out-Null }
    catch {
        if ($_.Exception.Message -ne 'Nonpositive difference at negative-control') { throw }
        $rejected = $true
    }
    if (-not $rejected) { throw 'Failed negative control' }
    "Rejected  $bad"
}
