@app.post("/wpa")
def wpa(data: dict):

    try:
        before = data.get("before_state", {})
        after = data.get("after_state", {})

        before_rrr = before.get("required_run_rate", 0)
        before_crr = before.get("current_run_rate", 0)

        after_rrr = after.get("required_run_rate", 0)
        after_crr = after.get("current_run_rate", 0)

        before_prob = 0.6 - ((before_rrr - before_crr) * 0.05)
        after_prob = 0.6 - ((after_rrr - after_crr) * 0.05)

        wpa_value = after_prob - before_prob

        return {"wpa": float(wpa_value)}

    except Exception as e:
        return {"error": str(e)}