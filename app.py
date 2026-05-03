import ollama
import json
import csv
import io
import os
from datetime import datetime
from flask import Flask, request, jsonify, send_file, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Nombre del modelo Ollama a usar (ajustar según tu configuración)
OLLAMA_MODEL = "qwen2.5vl:7b"

# Nombre del archivo CSV destino
CSV_FILENAME = "datos_extraidos.csv"

# Prompt de extracción
schema_instruction = """
Extract data from this delivery note (albarán / packing list) into the following JSON format:
{
  "header": {"doc_number": string, "date": string, "vendor_name": string, "vendor_cif": string},
  "items": [{"code": string, "description": string, "qty": int, "unit_price": double, "total_price": double}],
  "summary": {"total_items_qty": int, "total_items_price": double, "signed": bool, "observations": string}
}
Check whether the document is signed and make sure it is accurate. Return ONLY the JSON, no extra text.
"""

def save_to_csv(data_json, original_filename):
    header = data_json.get("header", {})
    items = data_json.get("items", [])
    summary = data_json.get("summary", {})
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    file_exists = os.path.isfile(CSV_FILENAME)
    
    fieldnames = [
        "timestamp", "file", 
        "doc_number", "date", "vendor_name", "vendor_cif",
        "code", "description", "qty", "unit_price", "total_price",
        "total_items_price", "signed"
    ]
    
    with open(CSV_FILENAME, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        
        for item in items:
            writer.writerow({
                "timestamp": timestamp,
                "file": original_filename,
                "doc_number": header.get("doc_number", ""),
                "date": header.get("date", ""),
                "vendor_name": header.get("vendor_name", ""),
                "vendor_cif": header.get("vendor_cif", ""),
                "code": item.get("code", ""),
                "description": item.get("description", ""),
                "qty": item.get("qty", 0),
                "unit_price": item.get("unit_price", 0.0),
                "total_price": item.get("total_price", 0.0),
                "total_items_price": summary.get("total_items_price", 0.0),
                "signed": "Sí" if summary.get("signed") else "No"
            })

@app.route("/", methods=["GET"])
def index():
    try:
        # index.html en la misma carpeta
        with open("index.html", encoding="utf-8") as f:
            return render_template_string(f.read())
    except FileNotFoundError:
        return "Error: No encontré el archivo index.html en la carpeta raíz.", 404

@app.route("/analyze", methods=["POST"])
def analyze():
    if 'file' not in request.files:
        return jsonify({"detail": "No hay archivo"}), 400
    
    file = request.files['file']
    try:
        img_content = file.read()
        
        response = ollama.chat(
            model=OLLAMA_MODEL,
            format="json",
            messages=[{
                "role": "user",
                "content": schema_instruction,
                "images": [img_content]
            }]
        )
        
        data = json.loads(response["message"]["content"])
        save_to_csv(data, file.filename)
        return jsonify({"status": "ok"})

    except Exception as e:
        print(f"Error en el servidor: {e}")
        return jsonify({"detail": str(e)}), 500

@app.route("/export", methods=["GET"])
def export_csv():
    if not os.path.isfile(CSV_FILENAME):
        return jsonify({"detail": "No hay datos acumulados"}), 404
    return send_file(CSV_FILENAME, as_attachment=True)

# Evitar error 404 del icono de la pestaña
@app.route('/favicon.ico')
def favicon():
    return '', 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)