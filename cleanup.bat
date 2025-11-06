@echo off
echo Cleaning up build and cache files...
if exist __pycache__ rmdir /s /q __pycache__
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
echo Cleanup complete.
pause
