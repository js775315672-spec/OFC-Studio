# OFC research preview (Windows)
Requires Python 3.11, a compatible llama-server.exe (tested upstream b5092 on Linux), and Qwen3-4B-Q4_K_M.gguf. Obtain these separately from official upstream releases. No paid API is required.

From the research directory in Command Prompt:
```cmd
START_MODEL.cmd "C:\models\llama-server.exe" "C:\models\Qwen3-4B-Q4_K_M.gguf"
```
Keep that window open. In a second Command Prompt:
```cmd
START_CONSOLE.cmd
```
Enter:
```text
중앙값 :: [1,3,8]
단어 수 :: "안녕 세계"
exit
```
File analysis: python ofc_workspace_cli.py --root workspace --file data.csv --column value "sum"
Run tests: python -m unittest discover -s . -p "test_*.py" -v

Verified: Linux actual console run 52680110230; Windows module tests and package run 52680941735. The two new launch scripts have not yet been verified with a Windows model. Files are trusted local inputs; this is not a security sandbox. No weights or executable are bundled. The console requires explicit JSON data after ::.
