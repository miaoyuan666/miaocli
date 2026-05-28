function miaocli {
    python "$PSScriptRoot\miaoyuan.py" $args
}
Set-Alias -Name miao -Value miaocli
Set-Alias -Name my -Value miaocli
