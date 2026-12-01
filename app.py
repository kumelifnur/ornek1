def welcome(name: str) -> str:
    """Return a short greeting for the demo."""
    safe_name = name.strip()[:40]
    return f"Merhaba, {safe_name}!"

if __name__ == "__main__":
    print(welcome("ornek1"))
