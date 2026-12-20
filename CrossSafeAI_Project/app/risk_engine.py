"""Conservative time-to-arrival risk rules for the CrossSafe AI prototype."""
def classify_risk(distance_m, speed_mps, stale=False, danger_s=3.0, caution_s=6.0):
    if stale or distance_m is None or speed_mps is None:
        return {"state":"UNKNOWN", "tta_s":None, "message":"Sensor data missing or stale — do not assume crossing is safe."}
    if distance_m < 0 or speed_mps <= 0:
        return {"state":"UNKNOWN", "tta_s":None, "message":"Invalid sensor reading — check sensing unit."}
    tta = distance_m / speed_mps
    if tta <= danger_s:
        state, msg = "DANGER", "Vehicle may arrive too soon. Wait; warning activated."
    elif tta <= caution_s:
        state, msg = "CAUTION", "Approaching vehicle detected. Wait for a larger gap."
    else:
        state, msg = "CLEAR", "No approaching vehicle inside the configured warning window. Look both ways."
    return {"state":state, "tta_s":round(tta,1), "message":msg}
