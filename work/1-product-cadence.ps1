param(
    [string]$DataDirectory = (Join-Path $PSScriptRoot '..\data'),
    [string]$OutputPath = (Join-Path $PSScriptRoot '1-product-cadence.json')
)

$ErrorActionPreference = 'Stop'
$classNames = @('AI20K Level 3-4', 'AI20K Level 2', '3A', '3B', '2A', '2B')
$learners = @(Import-Csv -LiteralPath (Join-Path $DataDirectory '01_learners.csv') -Encoding UTF8)
$eligible = @{}
foreach ($row in $learners) {
    if ($row.nhom_lop -in $classNames) { $eligible[$row.ma_hv] = $true }
}

function Get-Median($Values) {
    $ordered = @($Values | Sort-Object)
    if ($ordered.Count -eq 0) { return $null }
    $middle = [int][math]::Floor($ordered.Count / 2)
    if ($ordered.Count % 2 -eq 1) { return $ordered[$middle] }
    return ($ordered[$middle - 1] + $ordered[$middle]) / 2.0
}

function Get-Cadence($Rows) {
    $userDays = @{}
    $daily = @{}
    $hours = @{}
    foreach ($row in $Rows) {
        $day = $row.thoi_diem_vn.Substring(0, 10)
        $hour = $row.thoi_diem_vn.Substring(11, 2)
        if (-not $userDays.ContainsKey($row.ma_hv)) { $userDays[$row.ma_hv] = @{} }
        $userDays[$row.ma_hv][$day] = $true
        if (-not $daily.ContainsKey($day)) { $daily[$day] = @{} }
        $daily[$day][$row.ma_hv] = $true
        $hours[$hour] = 1 + $hours[$hour]
    }
    $gaps = @()
    $activeDays = @()
    $userWeeks = @()
    $repeating = 0
    foreach ($user in $userDays.Keys) {
        $days = @($userDays[$user].Keys | Sort-Object)
        $activeDays += $days.Count
        if ($days.Count -gt 1) { $repeating++ }
        $weekCounts = @{}
        for ($index = 0; $index -lt $days.Count; $index++) {
            $date = [datetime]::ParseExact($days[$index], 'yyyy-MM-dd', [cultureinfo]::InvariantCulture)
            if ($index -gt 0) {
                $previous = [datetime]::ParseExact($days[$index - 1], 'yyyy-MM-dd', [cultureinfo]::InvariantCulture)
                $gaps += [int]($date - $previous).TotalDays
            }
            $daysFromMonday = (([int]$date.DayOfWeek) + 6) % 7
            $week = $date.AddDays(-$daysFromMonday).ToString('yyyy-MM-dd')
            $weekCounts[$week] = 1 + $weekCounts[$week]
        }
        $userWeeks += @($weekCounts.Values)
    }
    [ordered]@{
        row_count = $Rows.Count
        user_count = $userDays.Count
        first_timestamp = ($Rows.thoi_diem_vn | Measure-Object -Minimum).Minimum
        last_timestamp = ($Rows.thoi_diem_vn | Measure-Object -Maximum).Maximum
        users_active_on_multiple_dates = $repeating
        median_active_dates_per_user = Get-Median $activeDays
        consecutive_active_date_gaps = [ordered]@{
            count = $gaps.Count
            median_days = Get-Median $gaps
            one_day = @($gaps | Where-Object { $_ -eq 1 }).Count
            two_to_three_days = @($gaps | Where-Object { $_ -ge 2 -and $_ -le 3 }).Count
            four_to_seven_days = @($gaps | Where-Object { $_ -ge 4 -and $_ -le 7 }).Count
            over_seven_days = @($gaps | Where-Object { $_ -gt 7 }).Count
        }
        active_user_calendar_weeks = [ordered]@{
            count = $userWeeks.Count
            median_active_dates = Get-Median $userWeeks
            one_to_three_active_dates = @($userWeeks | Where-Object { $_ -ge 1 -and $_ -le 3 }).Count
            seven_active_dates = @($userWeeks | Where-Object { $_ -eq 7 }).Count
        }
        daily_unique_users = @($daily.Keys | Sort-Object | ForEach-Object {
            [ordered]@{ date = $_; users = $daily[$_].Count }
        })
        rows_by_hour_vn = @($hours.Keys | Sort-Object | ForEach-Object {
            [ordered]@{ hour = $_; rows = $hours[$_] }
        })
    }
}

$sessions = @(Import-Csv -LiteralPath (Join-Path $DataDirectory '02_app_sessions.csv') -Encoding UTF8)
$classSessions = @($sessions | Where-Object { $eligible.ContainsKey($_.ma_hv) })
$videoOpens = @(Import-Csv -LiteralPath (Join-Path $DataDirectory '04_video_events.csv') -Encoding UTF8 |
    Where-Object { $_.su_kien -eq 'video_opened' -and $eligible.ContainsKey($_.ma_hv) })
$courseDays = @($videoOpens | Group-Object ngay_hoc | Sort-Object { [int]$_.Name } | ForEach-Object {
    $times = @($_.Group.thoi_diem_vn | Sort-Object)
    [ordered]@{
        course_day = [int]$_.Name
        opens = $_.Count
        users = @($_.Group.ma_hv | Sort-Object -Unique).Count
        calendar_dates = @($_.Group | ForEach-Object { $_.thoi_diem_vn.Substring(0, 10) } | Sort-Object -Unique).Count
        first_timestamp = $times[0]
        last_timestamp = $times[-1]
    }
})

$result = [ordered]@{
    scope = [ordered]@{
        purpose = 'Exploratory cadence for issue #2; not final active, retention, or account filtering for issue #5.'
        time_zone = 'Asia/Ho_Chi_Minh (timestamps already in Vietnam time; no conversion)'
        named_classes = $classNames
        included_accounts = $eligible.Count
        excluded_accounts = $learners.Count - $eligible.Count
        excluded_groups = @($learners | Where-Object { -not $eligible.ContainsKey($_.ma_hv) } |
            Select-Object -ExpandProperty nhom_lop -Unique)
        active_day_rule = 'At least one event on a calendar date; deduplicated by user and date.'
        week_rule = 'Monday-Sunday calendar weeks with activity; boundary weeks may be partial; not retention.'
        gap_rule = 'Calendar-day distance between consecutive distinct active dates of each user.'
    }
    sessions_all_accounts = Get-Cadence $sessions
    sessions_named_classes = Get-Cadence $classSessions
    video_opened_named_classes = Get-Cadence $videoOpens
    video_opened_by_course_day = $courseDays
}
$result | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $OutputPath -Encoding UTF8
Write-Output "Saved aggregate cadence evidence to $OutputPath"
