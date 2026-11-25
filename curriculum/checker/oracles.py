"""Instructor-only reference oracles used to validate assessment fixtures, never learner source."""
import re
from collections import Counter


def reference(task_id, value):
    if task_id == "receipt":
        subtotal = value["price_cents"] * value["quantity"]
        return {"subtotal_cents": subtotal, "total_cents": subtotal + 100}
    if task_id == "duration":
        n = value["seconds"]
        return {"hours": n // 3600, "minutes": n % 3600 // 60, "seconds": n % 60}
    if task_id == "fare":
        if any(type(age) is not int or not 0 <= age <= 120 for age in value):
            return {"error": "invalid_age"}
        fares = [200 if age < 12 else 500 if age < 65 else 300 for age in value]
        return {"fares": fares, "total_cents": sum(fares)}
    if task_id == "running-total":
        prefix, total = [], 0
        for item in value:
            total += item
            prefix.append(total)
        return {"prefix": prefix, "total": total}
    if task_id == "temperature":
        return [number * 9 / 5 + 32 if value["direction"] == "c_to_f" else (number - 32) * 5 / 9 for number in value["values"]]
    if task_id == "clamp":
        return [min(value["maximum"], max(value["minimum"], n)) for n in value["values"]]
    if task_id == "tokens":
        counts = Counter(value)
        return {"counts": [[key, counts[key]] for key in sorted(counts)], "total_tokens": len(value), "unique_tokens": len(counts)}
    if task_id == "stable-unique":
        return list(dict.fromkeys(value))
    if task_id == "inventory":
        stock, rejected = value["initial"], []
        for index, change in enumerate(value["changes"]):
            if stock + change < 0:
                rejected.append(index)
            else:
                stock += change
        return {"stock": stock, "rejected_indices": rejected}
    if task_id == "parse-integers":
        values, rejected = [], []
        for index, text in enumerate(value):
            if re.fullmatch(r"-?[0-9]+", text) and -1000000 <= int(text) <= 1000000:
                values.append(int(text))
            else:
                rejected.append(index)
        return {"values": values, "rejected_indices": rejected}
    if task_id == "intervals":
        return [a[0] < b[1] and b[0] < a[1] for a, b in value]
    if task_id == "search":
        counts = [(doc["id"], doc["tokens"].count(value["query"])) for doc in value["documents"]]
        records = [{"id": key, "count": count} for key, count in sorted(counts, key=lambda record: (-record[1], record[0])) if count]
        return {"matches": records, "total_occurrences": sum(record["count"] for record in records), "documents_matched": len(records)}
    raise ValueError(f"Unknown reference task: {task_id}")
