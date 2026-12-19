# Independent exact inequalities for contacts.md. No files or network needed.
Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"
"PowerShell $($PSVersionTable.PSVersion)"

function Confirm-ContactSign {
    param([string]$Name,[bigint]$Delta,[switch]$Reject)
    if (($Delta -gt 0) -eq $Reject.IsPresent) { throw "Unexpected sign at $Name" }
    if ($Reject) { "Rejected $Name  $Delta" } else { "$Name  $Delta" }
}

# Horner recursion for sum_{j=0}^7 (a/b)^j / j!
function Get-ContactExponential {
    param([bigint]$A,[bigint]$B)
    $num = [bigint]1
    $den = [bigint]1
    for ($j=7; $j -gt 0; $j--) {
        $den *= $B * $j
        $num = $den + $A * $num
    }
    [pscustomobject]@{Num=$num;Den=$den}
}

$l3 = Get-ContactExponential 11 10
$tail = Get-ContactExponential 7 4
$first = Get-ContactExponential 1 6
$second = Get-ContactExponential 47 25
$upper = Get-ContactExponential 7 10
$lower = Get-ContactExponential 69 100
Confirm-ContactSign "log-three" ($l3.Num-3*$l3.Den)
Confirm-ContactSign "exp-tail" (174*$tail.Num-1000*$tail.Den)
Confirm-ContactSign "sum-reciprocals" ($first.Num*$second.Num-$first.Den*$second.Num-$second.Den*$first.Num)
Confirm-ContactSign "log-two-upper" ($upper.Num-2*$upper.Den)
Confirm-ContactSign "log-two-lower" (800*(2*$lower.Den-$lower.Num)-2*[bigint]::Pow(69,8))

function Test-ContactParameters {
    param([int]$U,[int]$RShift,[int]$BShift,[int]$NPower,[int]$Exponent)
    $s = [bigint]::Pow(2,$U)
    $tau = 600*$s*$s
    $w = ($s*($s+1)*($s+2))/6
    $logR = $RShift + 6*$U
    $logB = $BShift + 6*$logR
    $rb = [bigint]::Pow(2,$logR+$logB)
    $r = [bigint]::Pow(2,$logR)
    "s=$s  log2(R)=$logR  log2(B)=$logB  log2(RB)=$($logR+$logB)  n=k^$NPower"
    Confirm-ContactSign "harmonic" ($s-75)
    Confirm-ContactSign "weight" (864*$tau-713200)
    Confirm-ContactSign "derivative" (47*$tau-3000*(3*$s)*(3*$s+1))
    Confirm-ContactSign "contact" ((690*$U+1750-3*47-3*2710)*$s-216000)
    Confirm-ContactSign "elimination" ($s*$s-(2*$s+1)*(3+5*$U))
    Confirm-ContactSign "slots" ($s*$s*$s-5*$w)
    $kappa = [bigint]::Pow(10,17)*$s*$s
    Confirm-ContactSign "mask" ($r*8*$s-(8*$s+1)*($kappa+1)*128*$s*$w)
    Confirm-ContactSign "geometry" ([bigint]::Pow(2,18)-6*200*200)
    Confirm-ContactSign "gap" (85*[bigint]::Pow(2,$BShift)-16*[bigint]::Pow(2,18))
    if ($NPower -lt 4) { throw "Incomplete sign family" }
    $logX3 = 3*($NPower*$rb+$logB)
    $threshold = [bigint]::Pow(2,$Exponent)
    if ($logX3 -ge $threshold) { throw "Tower bound failed" }
    if ($logX3 -le ($threshold/2)) { throw "Smaller exponent not rejected" }
    "Accepted exponent $Exponent and rejected $($Exponent-1) for the X-cubed comparison"
    if (20000 -ge [bigint]::Pow(2,15)) { throw "Invalid multiplier bound" }
    $upperLog = $NPower*$rb+$logB+15
    if ($upperLog -ge ($threshold/2)) { throw "Linear threshold failed" }
    "Accepted exponent $($Exponent-1) for the exp(10000 X) comparison"
}

Test-ContactParameters 12 80 24 20 1094
Test-ContactParameters 10 62 16 4 874
Confirm-ContactSign "weaker-exp-tail" (173*$tail.Num-1000*$tail.Den) -Reject
Confirm-ContactSign "smaller-gap-margin" (85*[bigint]::Pow(2,15)-16*[bigint]::Pow(2,18)) -Reject
Confirm-ContactSign "strict-equality" 0 -Reject
