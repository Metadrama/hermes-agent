import sys

with open('agent/gemini_native_adapter.py', 'r', encoding='utf-8') as f:
    text = f.read()

target = """        if role in {"tool", "function"}:
            contents.append(
                {
                    "role": "user",
                    "parts": [
                        _translate_tool_result_to_gemini(
                            msg,
                            tool_name_by_call_id=tool_name_by_call_id,
                        )
                    ],
                }
            )
            continue"""

replacement = """        if role in {"tool", "function"}:
            part = _translate_tool_result_to_gemini(
                msg,
                tool_name_by_call_id=tool_name_by_call_id,
            )
            if contents and contents[-1].get("role") == "user" and any("functionResponse" in p for p in contents[-1].get("parts", [])):
                contents[-1]["parts"].append(part)
            else:
                contents.append(
                    {
                        "role": "user",
                        "parts": [part],
                    }
                )
            continue"""

if target in text:
    with open('agent/gemini_native_adapter.py', 'w', encoding='utf-8') as f:
        f.write(text.replace(target, replacement))
    print("Replaced successfully")
else:
    print("Target not found")
