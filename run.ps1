# Run the project (PowerShell). Tries the py launcher first, then python.
if (Get-Command py -ErrorAction SilentlyContinue) {
    py -3 -m oop_demo.main
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    python -m oop_demo.main
} else {
    Write-Error "Python not found. Install Python from https://python.org"
}
