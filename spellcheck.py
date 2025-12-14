from flask import Flask, render_template, request, jsonify
from spellchecker import SpellChecker

app = Flask(__name__)
spell = SpellChecker()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check_spelling():
    text = request.json["text"]

    words = text.split()
    misspelled = spell.unknown(words)

    corrections = []
    corrected_words = []

    for word in words:
        if word in misspelled:
            suggestion = spell.correction(word)
            corrections.append({
                "word": word,
                "suggestion": suggestion
            })
            corrected_words.append(suggestion)
        else:
            corrected_words.append(word)

    corrected_text = " ".join(corrected_words)

    # Terminal output (important for marks)
    print("[TERMINAL] Original Text:", text)
    print("[TERMINAL] Corrected Text:", corrected_text)
    print("[TERMINAL] Misspelled Words:", corrections)

    return jsonify({
        "original": text,
        "corrected": corrected_text,
        "corrections": corrections
    })

if __name__ == "__main__":
    app.run(debug=True)
