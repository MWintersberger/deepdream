from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List

from flask import Flask, abort, jsonify, render_template, request

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "artworks.json"


def load_items() -> List[Dict[str, Any]]:
    with DATA_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


ITEMS = load_items()


app = Flask(__name__)


def build_filter_options(items: Iterable[Dict[str, Any]]) -> Dict[str, List[str]]:
    def collect(key: str) -> List[str]:
        values = set()
        for item in items:
            value = item.get(key)
            if isinstance(value, list):
                values.update(value)
            elif isinstance(value, str):
                values.add(value)
        return sorted(values)

    return {
        "type": collect("type"),
        "material": collect("material"),
        "era": collect("era"),
        "origin": collect("origin"),
        "location": collect("location"),
    }


def matches_text(item: Dict[str, Any], query: str) -> bool:
    haystack = " ".join(
        str(value)
        for key, value in item.items()
        if key
        not in {
            "image_urls",
            "id",
        }
    ).lower()
    return query.lower() in haystack


def matches_category(item: Dict[str, Any], field: str, expected: str) -> bool:
    value = item.get(field)
    if not expected:
        return True
    if isinstance(value, list):
        return expected in value
    if isinstance(value, str):
        return expected == value
    return False


def filter_items(params: Dict[str, str]) -> List[Dict[str, Any]]:
    search_text = params.get("q", "").strip()
    type_filter = params.get("type", "")
    material_filter = params.get("material", "")
    era_filter = params.get("era", "")
    origin_filter = params.get("origin", "")
    location_filter = params.get("location", "")

    filtered = []
    for item in ITEMS:
        if search_text and not matches_text(item, search_text):
            continue
        if not matches_category(item, "type", type_filter):
            continue
        if not matches_category(item, "material", material_filter):
            continue
        if not matches_category(item, "era", era_filter):
            continue
        if not matches_category(item, "origin", origin_filter):
            continue
        if not matches_category(item, "location", location_filter):
            continue
        filtered.append(item)
    return filtered


@app.route("/")
def index() -> str:
    params = request.args.to_dict()
    results = filter_items(params)
    return render_template(
        "index.html",
        items=results,
        filter_options=build_filter_options(ITEMS),
        active_params=params,
    )


@app.route("/item/<item_id>")
def detail(item_id: str) -> str:
    item = next((entry for entry in ITEMS if entry["id"] == item_id), None)
    if not item:
        abort(404)
    return render_template("detail.html", item=item)


@app.route("/api/items")
def api_items():
    params = request.args.to_dict()
    results = filter_items(params)
    return jsonify({"count": len(results), "items": results})


if __name__ == "__main__":
    app.run(debug=True)
