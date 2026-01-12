run:
	clang -O1 -S -emit-llvm test.c -o test.ll
	uv run main.py
