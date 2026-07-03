from deep_translator import GoogleTranslator

print("=== Language Translation Tool ===")

text = input("Enter text to translate: ")
source = input("Enter source language (e.g., english): ").lower()
target = input("Enter target language (e.g., hindi): ").lower()

try:
    translated = GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

    print("\nTranslated Text:")
    print(translated)

except Exception as e:
    print("Error:", e)