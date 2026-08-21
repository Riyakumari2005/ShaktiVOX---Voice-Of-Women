# import pickle
# from flask import Blueprint, request, jsonify

# ml_bp = Blueprint("ml", __name__)

# # model load
# with open("model.pkl", "rb") as f:
#     model = pickle.load(f)

# @ml_bp.route("/predict", methods=["POST"])
# def predict():
#     data = request.json

#     lat = data.get("lat")
#     lon = data.get("lon")

#     prediction = model.predict([[lat, lon]])[0]

#     result = "Unsafe 🔴" if prediction == 1 else "Safe 🟢"

#     return jsonify({
#         "risk": result
#     })


# import pickle
# from flask import Blueprint, request, jsonify
# from geopy.geocoders import Nominatim

# ml_bp = Blueprint("ml", __name__)

# # 🔥 Load ML Model
# with open("model.pkl", "rb") as f:
#     model = pickle.load(f)

# # 🔥 Load NCRB dictionary (paste your dict here if needed)


# state_risk_dict = {'A&N Islands': 0.0005148337924203031, 'ALL INDIA ': 0.041941240855259014, 'ALL INDIA K&A':
#                     0.12140001665503422, 'All India': 0.8096670051349955, 'Andhra Pradesh': 0.24607859059763507, 
#                     'Arunachal Pradesh': 0.0018486167810051635, 'Assam': 0.08660157707531158, 'Bihar': 0.07941276741796821,
#                       'Chandigarh': 0.0019820410882454564, 'Chhattisgarh': 0.0425559128362005, 'D&N Haveli': 0.0002148591430386788, 
#                       'Daman & Diu': 9.937810470311481e-05, 'Delhi UT': 0.04506336964468187, 'Goa': 0.0013333229047667904, 'Gujarat': 0.0810801111746538,
#                         'Haryana': 0.05253605101777442, 'Himachal Pradesh': 0.009857295802149236, 'Jammu & Kashmir': 0.02678746013948821, 'Jharkhand': 0.030337466879716148, 'Karnataka':
#                           0.0751252463173741, 'Kerala': 0.0859100710967524, 'Lakshadweep': 0.0, 'Madhya Pradesh': 0.16936789544319183, 'Maharashtra': 0.1550671101261228, 'Manipur':
#                             0.0020032049438766754, 'Meghalaya': 0.0018449361104606037, 'Mizoram': 0.0015776274121619476, 'Nagaland': 0.0003906111615414096, 'Odisha': 0.07507279676211412,
#                              'Puducherry': 0.0012702914216912037, 'Punjab': 0.02745412159187161, 'Rajasthan': 0.16465525689470106, 'Sikkim': 0.0004922896853348743, 'TOTAL Crime against Women': 1.0,
#                                'Tamil Nadu': 0.08645435025352918, 'Tripura': 0.011554545007009377, 'Uttar Pradesh': 0.20906576760154164, 'Uttarakhand': 0.01091226799698369, 'West Bengal': 0.18788718928814452}

# # 🔥 State mapping (important)
# state_mapping = {
#     "Delhi": "Delhi UT",
#     "Andaman and Nicobar Islands": "A&N Islands",
#     "Dadra and Nagar Haveli": "D&N Haveli"
# }

# # 🔥 Geolocator
# geolocator = Nominatim(user_agent="shaktivox")

# def get_state(lat, lon):
#     try:
#         location = geolocator.reverse(f"{lat}, {lon}")
#         address = location.raw.get('address', {})
#         return address.get('state', '')
#     except:
#         return ""


# # 🚀 FINAL PREDICTION API
# @ml_bp.route("/predict", methods=["POST"])
# def predict():
#     data = request.json

#     lat = data.get("lat")
#     lon = data.get("lon")

#     # ✅ ML prediction
#     ml_pred = model.predict([[lat, lon]])[0]

#     # ✅ Auto state detect
#     state = get_state(lat, lon)

#     # ✅ Fix state name
#     mapped_state = state_mapping.get(state, state)

#     # ✅ NCRB weight
#     state_weight = state_risk_dict.get(mapped_state, 0.5)

#     # ✅ FINAL HYBRID SCORE
#     final_score = (ml_pred * 0.7) + (state_weight * 0.3)

#     result = "Unsafe 🔴" if final_score > 0.5 else "Safe 🟢"

#     return jsonify({
#         "state": state,
#         "mapped_state": mapped_state,
#         "risk": result,
#         "score": round(final_score, 2)
#     })


import pickle
from flask import Blueprint, request, jsonify
from geopy.geocoders import Nominatim

ml_bp = Blueprint("ml", __name__)

# 🔥 Load ML Model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# 🔥 NCRB DATA
# state_risk_dict = {
#     'Uttar Pradesh': 0.21,
#     'Delhi UT': 0.045,
#     'Maharashtra': 0.15,
#     'Bihar': 0.08,
#     'Kerala': 0.08,
#     'Rajasthan': 0.16,
#     'West Bengal': 0.18,
#     'Madhya Pradesh': 0.17
# }



state_risk_dict = {'A&N Islands': 0.0005148337924203031, 'ALL INDIA ': 0.041941240855259014, 'ALL INDIA K&A':
                    0.12140001665503422, 'All India': 0.8096670051349955, 'Andhra Pradesh': 0.24607859059763507, 
                    'Arunachal Pradesh': 0.0018486167810051635, 'Assam': 0.08660157707531158, 'Bihar': 0.07941276741796821,
                      'Chandigarh': 0.0019820410882454564, 'Chhattisgarh': 0.0425559128362005, 'D&N Haveli': 0.0002148591430386788, 
                      'Daman & Diu': 9.937810470311481e-05, 'Delhi UT': 0.04506336964468187, 'Goa': 0.0013333229047667904, 'Gujarat': 0.0810801111746538,
                        'Haryana': 0.05253605101777442, 'Himachal Pradesh': 0.009857295802149236, 'Jammu & Kashmir': 0.02678746013948821, 'Jharkhand': 0.030337466879716148, 'Karnataka':
                          0.0751252463173741, 'Kerala': 0.0859100710967524, 'Lakshadweep': 0.0, 'Madhya Pradesh': 0.16936789544319183, 'Maharashtra': 0.1550671101261228, 'Manipur':
                            0.0020032049438766754, 'Meghalaya': 0.0018449361104606037, 'Mizoram': 0.0015776274121619476, 'Nagaland': 0.0003906111615414096, 'Odisha': 0.07507279676211412,
                             'Puducherry': 0.0012702914216912037, 'Punjab': 0.02745412159187161, 'Rajasthan': 0.16465525689470106, 'Sikkim': 0.0004922896853348743, 'TOTAL Crime against Women': 1.0,
                               'Tamil Nadu': 0.08645435025352918, 'Tripura': 0.011554545007009377, 'Uttar Pradesh': 0.20906576760154164, 'Uttarakhand': 0.01091226799698369, 'West Bengal': 0.18788718928814452}

# 🔥 State mapping
state_mapping = {
    "Delhi": "Delhi UT",
    "Andaman and Nicobar Islands": "A&N Islands",
    "Dadra and Nagar Haveli": "D&N Haveli"
}

# 🔥 Geolocator (IMPORTANT timeout fix)
geolocator = Nominatim(user_agent="shaktivox", timeout=3)

def get_state(lat, lon):
    try:
        location = geolocator.reverse(f"{lat}, {lon}", language="en")
        address = location.raw.get('address', {})
        return address.get('state', '')
    except Exception as e:
        print("Geolocation error:", e)
        return ""

# 🚀 FINAL API
@ml_bp.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        lat = data.get("lat")
        lon = data.get("lon")

        print("📍 LAT:", lat, "LON:", lon)

        # ✅ ML prediction
        ml_pred = model.predict([[lat, lon]])[0]

        # ✅ Detect state
        state = get_state(lat, lon)
        mapped_state = state_mapping.get(state, state)

        print("STATE:", state)
        print("MAPPED:", mapped_state)

        # ❗ FIX: safe default (NOT 0.5)
        state_weight = state_risk_dict.get(mapped_state, 0.1)

        print("STATE WEIGHT:", state_weight)
        print("ML PRED:", ml_pred)

        # ✅ FINAL SCORE (balanced)
        final_score = (ml_pred * 0.6) + (state_weight * 0.4)

        # ✅ BETTER THRESHOLD
        if final_score >= 0.65:
            risk = "High Risk 🔴 Unsafe"
        elif final_score >= 0.35:
            risk = "Medium Risk ⚠"
        else:
            risk = "Low Risk 🟢 Safe"

        return jsonify({
            "state": state,
            "mapped_state": mapped_state,
            "risk": risk,
            "score": round(final_score, 2)
        })

    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"error": "Prediction failed"}), 500