def format_result(operation: str, result: float, version: str = "dev") -> str:
    return f"[{version}] {operation} = {result}"
