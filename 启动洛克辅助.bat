@echo off
chcp 65001 > nul
title 洛克辅助
cd /d "D:\MyTools\洛克"
python roco_auto.py
if %errorlevel% neq 0 pause
